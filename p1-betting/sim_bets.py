import numpy as np
import matplotlib.pyplot as plt


n_bets = 3
rng = np.random.default_rng(1)
rng2 = np.random.default_rng(2)
sample = rng.random(n_bets)

##########Version 1##########
def simulate_one_path(p, b, f, sample):
    if p < 0 or p > 1:
        raise ValueError("p is outside of the range of a probability.")
    truth_table_vec = (sample < p)
    wealth_path = [1]*(len(sample) + 1)
    for i in range(1, len(sample) + 1):
        if truth_table_vec[i-1]:
            wealth_path[i] = wealth_path[i-1] + f*wealth_path[i-1]*b
        else:
            wealth_path[i] = wealth_path[i-1] - f*wealth_path[i-1]
    return wealth_path

print("Check 1: f=0", simulate_one_path(.5, 1, 0, sample), [1]*(3 + 1))

print("Check p=1", simulate_one_path(1, 1, .5, sample)[-1], (1+1*.5)**(3))

print("Check f =.2 and b=1", simulate_one_path(.5, 1, .2, sample), [1, .8, .64, .768])


f_vec = np.linspace(0, 1, 21)


##########Version 2##########
def simulate_bets(p, b, f, n_bets, n_paths, RNG):
    if p < 0 or p > 1:
        raise ValueError("p is outside of the range of a probability.")
    bern_matrix = (RNG.random((n_paths,n_bets)) < p).astype(int)
    prod_matrix = np.where(bern_matrix, 1 + f*b, 1-f)
    path_matrix = np.cumprod(prod_matrix, axis = 1)
    ones_column = np.ones((path_matrix.shape[0], 1))
    path_matrix_ones = np.hstack((ones_column, path_matrix))
    return path_matrix_ones

print(simulate_bets(1, 1, 1, 1, 1, rng)[:, -1])

def four_stats(p, b, f_vec, n_bets, n_paths, RNG):
    mean_vec = []
    median_vec = []
    five_quantile = []
    ninetyfive_quantile = []
    average_log_vec = []
    std_err_vec = []
    for f in f_vec:
        X = simulate_bets(p, b, f, n_bets, n_paths, RNG)
        last_column = X[:, -1]
        mean_vec += [np.mean(last_column)]
        median_vec += [np.median(last_column)]
        five_quantile += [np.quantile(last_column, .05)]
        ninetyfive_quantile += [np.quantile(last_column, .95)]
        average_log_vec += [np.mean((np.log(last_column)/n_bets))]
        std_err_vec += [np.std((np.log(last_column)/n_bets), ddof=1)/np.sqrt(n_paths)]
        

    return mean_vec, median_vec, five_quantile, ninetyfive_quantile, average_log_vec, std_err_vec

if __name__ == "__main__":
    
    Y = four_stats(.55, 1, f_vec, 200, 10000, rng)

    X = four_stats(.55, 1, f_vec, 200, 10000, rng2)

    stat_mean_x = X[0]
    stat_median_x = X[1]
    stat_five_quantile_x = X[2]
    stat_ninetyfive_quantile_x = X[3]
    stat_log_average_x = X[4]
    stat_std_err_x = X[5]


    stat_mean_y = Y[0]
    stat_median_y = Y[1]
    stat_five_quantile_y = Y[2]
    stat_ninetyfive_quantile_y = Y[3]
    stat_log_average_y = Y[4]
    stat_std_err_y = Y[5]

    g_func_vec = .55*np.log(1+ f_vec) + .45*np.log(1-f_vec)

    plt.plot(f_vec, stat_mean_y, label ="stake percentages vs mean seed 1", linestyle = "--")
    plt.plot(f_vec, stat_median_y, label = "stake percentages vs median seed 1", linestyle = "--")
    plt.plot(f_vec, stat_ninetyfive_quantile_y, label = "stake percentages vs .95 quantile seed 1", linestyle = "--")
    plt.plot(f_vec, stat_five_quantile_y, label = "stake percentages vs .05 quantile seed 1", linestyle = "--")
    plt.yscale("log")
    plt.xlabel("stake percentages")
    plt.ylabel("final wealth W_200 (log scale)")
    plt.legend()

    plt.plot(f_vec, stat_mean_x, label ="stake percentages vs mean seed 2")
    plt.plot(f_vec, stat_median_x, label = "stake percentages vs median seed 2")
    plt.plot(f_vec, stat_ninetyfive_quantile_x, label = "stake percentages vs .95 quantile seed 2")
    plt.plot(f_vec, stat_five_quantile_x, label = "stake percentages vs .05 quantile seed 2")
    plt.yscale("log")
    plt.ylabel("final wealth W_200 (log scale)")
    plt.legend()

    plt.figure()
    plt.plot(f_vec, g_func_vec, label = "stake percentages vs g(f)")
    plt.errorbar(f_vec, stat_log_average_x, xerr = 0, yerr = 1.96*np.array(stat_std_err_x), label = "stake percentages vs average log(end wealth)")
    plt.xlabel("stake percentage seed 2")
    plt.ylabel("average of log(end wealth)")
    plt.xlim(0, .3)
    plt.ylim(-.017, .010)
    plt.legend()
    plt.show()



    #f=1 is dropped in the plot because the mean of log(W) = -inf, and the standard error becomes nan. 
    #Any loss staking your entire wealth results in losing your entire wealth and so therefore W=0, and log(0) is undefined.  

    #Q1: At f = 1, what fraction of the 10,000 paths end at zero (np.mean(last_column == 0)), and what did each plot do there?
    #A1: At f =1 the fraction of 10k paths that end at zero is 1, meaning that all of them do. At f=1, no values for the graphs are given. The values plummet to zero for each graph around .95.  

    #Q2: As f rises, which of the mean and the median describes what will happen to you, and why do they differ?
    #A2: As f rises, the median describes what will happen to you better than the mean because the median does not take into account how large certain values can be
    #only where half of the data set lies below. As the stake increases, we get more values getting smaller and smaller and so the median decreases and reflects
    # the fact that more paths are achieving less wealth. Unlike the mean which becomes skewed by larger values regardless of whether there are more paths with significantly smaller
    #end wealth values. 

    #Q3: After the second-seed run, which curve in plot 1 moved the most, and what does that say about 10,000 paths?
    #A3: After the second-seed run, the curve which differed the most from the original seed was the mean curve.
    # This says that the mean of the 10k paths has a higher degree of variability and so 10k paths is not sufficient for a reliable estimate of the behavior. 
    # The median has almost perfect overlap and so therefore the median is a much more reliable statistic for 10k simulations.    