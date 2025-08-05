import os
from time import time as time
import numpy as np
import pandas as pd
import csv
import math
from scipy.spatial import distance
# from scipy.spatial.distance import pdist
# from kcenter_baseline import fairKcenter
from sevenApprox import sevenApprox
# from ourAlg import threeApprox
from three_plus_three_m import three_plus_three_m
from five_a import five_a_m
from one_plus_two_sqrt_threeApprox import one_plus_two_sqrt_three
from fiveApprox import fiveApprox
from fourApprox import fourApprox
from chip import chip
from collections import Counter

from copy import deepcopy

numIter = 2  # Number of iterations
percentEachGroup = 0.0001   # Percentage of member for each group
# PATH = "/Users/jcq/Desktop/OK/MyPapers/Guo/IJCAI2024/dataset_runtime/credit_sex.npz"

dataset = 'athlete'


import pandas as pd
from sklearn.preprocessing import MinMaxScaler
def norm():
    # 读取 CSV 文件
    # file_path = "your_file.csv"  # 请替换为你的文件路径
    df = pd.read_csv(PATH_o,header = None)

    # 分离最后一列
    features = df.iloc[:, :-1]  # 取前面的列
    labels = df.iloc[:, -1]  # 取最后一列

    # 归一化（0-1 归一化）
    scaler = MinMaxScaler()
    normalized_features = scaler.fit_transform(features)

    # 转换为 DataFrame
    normalized_df = pd.DataFrame(normalized_features, columns=features.columns)

    # 重新合并最后一列
    normalized_df[''] = labels  # 确保最后一列仍然保留

    # 输出结果或保存
    print(normalized_df.head())  # 显示归一化后的前几行
    normalized_df.to_csv(PATH, index=False, header = False)  # 保存到新文件
# four Approx
def evaluate(X, C):
    min_distances = np.min(distance.cdist(X, np.array(C)), axis=1)
    return max(min_distances)


import re


def extract_constraints(file_path, target_filename):
    constraints_list = []

    # 定义正则表达式模式
    pattern = re.compile(
        r'path:\s*(?P<path>[^;]+);\s*constraints:\s*\[(?P<constraints>[^\]]+)\]'
    )

    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            match = pattern.search(line)
            if match:
                path = match.group('path').strip()
                constraints_str = match.group('constraints').strip()

                # 提取文件名部分（假设文件名是路径的最后一部分）
                # filename = path.split('/')[-1]

                if path == target_filename:
                    # 将 constraints 字符串转换为整数列表
                    constraints = [int(num) for num in constraints_str.split()]
                    break
                    # constraints_list.extend(constraints)

    return constraints

def extract_constraints_real(file_path):

    df = pd.read_csv(file_path)  # 适用于 CSV 文件, 若是其他格式, 可更改 read_ 方法

    # 获取最后一列
    last_column = df.iloc[:, -1]

    # 统计不同标记的个数
    counts = last_column.value_counts()

    # 输出结果
    return counts


############## real world dataset: approximation ratio #####################
PATH_o = "/Users/jcq/Desktop/myPaper/first/dataset/"+dataset+"/"+dataset+".csv"
PATH = "/Users/jcq/Desktop/myPaper/first/dataset/"+dataset+"/"+dataset+"_norm.csv"
def Simu_approx(iterN):
    for r in range(1):
        counts_m = extract_constraints_real(PATH)
        data_lines = np.sum(counts_m)
        for rr in range(1,11):
            for rounds in range(iterN):
                totalTime = []
                totalLoss = []
                constraints = [math.ceil(x * percentEachGroup * rr) for x in counts_m]
                print(constraints)
                # 4-Approx
                # start = time()
                # C = fourApprox(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                #
                # totalLoss.append(max_cost)
                #
                # # 5-Approx-a Jones based
                # start = time()
                # C = five_a_m(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                # totalLoss.append(max_cost)
                #
                # # 5-Approx-b
                # start = time()
                # C = fiveApprox(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                # totalLoss.append(max_cost)
                #
                # # '1+2√3-Approx',
                # start = time()
                # C = one_plus_two_sqrt_three(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                #
                # totalLoss.append(max_cost)
                #
                # # '3+3√3-Approx',
                # start = time()
                # C = three_plus_three_m(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                #
                # totalLoss.append(max_cost)
                # #
                # # '7-Approx'
                # start = time()
                # C = sevenApprox(constraints, 0.1, PATH)
                # totalTime.append(time() - start)
                #
                # max_cost = 0
                # with open(PATH, 'r') as csvfile:
                #     csv_reader = csv.reader(csvfile)
                #     next(csv_reader)
                #     for row in csv_reader:
                #         X = [float(item) for item in row[:-1]]
                #         cost = evaluate([X], C)
                #         max_cost = max(max_cost, cost)
                #
                # totalLoss.append(max_cost)

                # 'two pass (3-Approx)'
                start = time()
                C = chip(constraints, 0.1, PATH, data_lines)
                totalTime.append(time() - start)

                max_cost = 0
                with open(PATH, 'r') as csvfile:
                    csv_reader = csv.reader(csvfile)
                    next(csv_reader)
                    for row in csv_reader:
                        X = [float(item) for item in row[:-1]]
                        print(C)
                        cost = evaluate([X], C)
                        max_cost = max(max_cost, cost)

                totalLoss.append(max_cost)
                n_star = [percentEachGroup * rr] * len(totalLoss)
                data_star = [dataset] * len(totalLoss)
                data = {
                    'dataset': data_star,
                    'alg': ['two pass (3-Approx)'], #'1+2√3-Approx','3+3√3-Approx',,'5-ApproxB','1+2√3-Approx'，,'two pass (3-Approx)'
                    'approx': totalLoss,
                    'runtime': totalTime,
                    'percent': n_star
                }
                print(data)

                # 创建DataFrame
                df = pd.DataFrame(data)

                file_exists = os.path.isfile('output/real_data_exp.csv')
                # 将DataFrame保存为CSV文件
                # df.to_csv('output/simu_klein.csv',mode='a',index=False)
                df.to_csv('output/real_data_exp.csv', mode='a', index=False, header=not file_exists)



# print("Four Approx")
norm()

Simu_approx(numIter)





def wrapperFour(iterN):
    # PATH = '/Users/jcq/Desktop/fair k-center/dataset/simulated/euclidean.csv'
    # PATH1 = '/Users/jcq/Desktop/fair k-center/dataset/simulated/euclidean_classtable.txt'
    for r in range(1900, 9900, 2000):

        # PATH = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events.csv"
        PATH = "/Users/jcq/Desktop/fair k-center/dataset/klein/klein_output_"+str(r)+".csv"
        # df = pd.read_csv(PATH)
        # value_counts = df['Sex'].value_counts()
        for rr in range(10):
            PATH1 = '/Users/jcq/Desktop/fair k-center/dataset/klein/klein_classtable_'+str(r)+'_'+str(rr)+'.txt'
            for rounds in range(iterN):

                totalTime = []
                totalLoss = []
                constraints = [2,2]
                print(constraints)
                # with open('output_athlete.txt', 'a') as file:
                #     file.write(f'constraint: {constraints}\n')
                for i in range(iterN):
                    start = time()
                    # PATH1 = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events_shuffled_output" + str(i) + ".csv"
                    # C = fiveApprox(constraints, 0.1, PATH)
                    C = fourApprox(constraints, 0.1, PATH,PATH1)
                    # C = three_plus_three_m(constraints, 0.1, PATH,PATH1)
                    # C = sevenApprox(constraints, 0.1, PATH)
                    # C = one_plus_two_sqrt_three(constraints, 0.1, PATH)
                    # C = three_plus_three_m(constraints, 0.1, PATH, PATH1)
                    elapse = time() - start
                    max_cost = 0

                    with open(PATH, 'r') as csvfile:
                        csv_reader = csv.reader(csvfile)
                        next(csv_reader)
                        for row in csv_reader:
                            # print(row)
                            # group = int(group_file.readline().strip())
                            X = [float(item) for item in row]
                            cost = evaluate([X], C)
                            max_cost = max(max_cost, cost)

                    totalLoss.append(max_cost/0.5)
                    totalTime.append(elapse)

                data = {
                    'alg': ['Algorithm1', 'Algorithm2', 'Algorithm3'],
                    'approx': [1.5, 2.0, 1.8],
                    'runtime': [100, 200, 150],
                    '#n': [1000, 2000, 1500]
                }

                # 创建DataFrame
                df = pd.DataFrame(data)

                # 将DataFrame保存为CSV文件
                df.to_csv('output.csv', index=False)

                with open('output_athlete.txt', 'a') as file:
                    for i in range(0, 1):
                        mean_loss = np.mean(totalLoss)
                        print(f"Mean loss: {mean_loss}")
                        file.write(f'cost: {totalLoss}\n')
                        file.write(f'mean loss: {mean_loss},\n')

                        mean_time = np.mean(totalTime)
                        print(f"Mean runtime: {mean_time}")
                        file.write(f'runtime: {totalTime}\n')
                        file.write(f'mean runtime: {mean_time},\n')

# print("Four Approx")
# wrapperFour(numIter)


# import os
# from time import time as time
# import numpy as np
# import pandas as pd
# import csv
# import math
# from scipy.spatial import distance
# from scipy.spatial.distance import pdist
# from kcenter_baseline import fairKcenter
# from sevenApprox import sevenApprox
# from ourAlg import threeApprox
# from three_plus_three_m import three_plus_three_m
# from five_a import five_a_m
# from one_plus_two_sqrt_threeApprox import one_plus_two_sqrt_three
# from fiveApprox import fiveApprox
# from fourApprox import fourApprox
# from chip import chip
#
# from copy import deepcopy
#
# numIter = 10  # Number of iterations
# percentEachGroup = 0.0001  # Percentage of member for each group
# # PATH = "/Users/jcq/Desktop/OK/MyPapers/Guo/IJCAI2024/dataset_runtime/credit_sex.npz"
#
#
# # four Approx
# def evaluate(X, C):
#     min_distances = np.min(distance.cdist(X, np.array(C)), axis=1)
#     return max(min_distances)
#
#
# import re
#
#
# def extract_constraints(file_path, target_filename):
#     constraints_list = []
#
#     # 定义正则表达式模式
#     pattern = re.compile(
#         r'path:\s*(?P<path>[^;]+);\s*constraints:\s*\[(?P<constraints>[^\]]+)\]'
#     )
#
#     with open(file_path, 'r', encoding='utf-8') as file:
#         for line in file:
#             match = pattern.search(line)
#             if match:
#                 path = match.group('path').strip()
#                 constraints_str = match.group('constraints').strip()
#
#                 # 提取文件名部分（假设文件名是路径的最后一部分）
#                 # filename = path.split('/')[-1]
#
#                 if path == target_filename:
#                     # 将 constraints 字符串转换为整数列表
#                     constraints = [int(num) for num in constraints_str.split()]
#                     break
#                     # constraints_list.extend(constraints)
#
#     return constraints
#
#
#
#
#
# data_file  = "/Users/jcq/Desktop/myPaper/first/dataset/klein/klein_output_constraint.txt"
# def Simu_approx(iterN):
#     for r in range(2000, 10001, 2000):
#         for rr in range(10):
#             PATH = "dataset/klein/klein_output_" + str(r) +'_' + str(rr) + "_sorted.csv"
#             # PATH1 = 'dataset/klein/klein_classtable_' + str(r) + '_' + str(rr) + '.txt'
#             constraints = extract_constraints(data_file, PATH)
#             # print(f"Constraints for '{target_filename}': {constraints}")
#             for rounds in range(iterN):
#                 totalTime = []
#                 totalLoss = []
#                 print(constraints)
#                 # # 4-Approx
#                 # start = time()
#                 # C = fourApprox(constraints, 0.1, PATH)
#                 # totalTime.append(time() - start)
#                 #
#                 # max_cost = 0
#                 # with open(PATH, 'r') as csvfile:
#                 #     csv_reader = csv.reader(csvfile)
#                 #     next(csv_reader)
#                 #     for row in csv_reader:
#                 #         X = [float(item) for item in row[:-1]]
#                 #         cost = evaluate([X], C)
#                 #         max_cost = max(max_cost, cost)
#                 #
#                 # totalLoss.append(max_cost / 0.5)
#
#                 # 5-Approx-a Jones based
#                 start = time()
#                 C = five_a_m(constraints, 0.1, PATH)
#                 totalTime.append(time() - start)
#
#                 max_cost = 0
#                 with open(PATH, 'r') as csvfile:
#                     csv_reader = csv.reader(csvfile)
#                     next(csv_reader)
#                     for row in csv_reader:
#                         X = [float(item) for item in row[:-1]]
#                         cost = evaluate([X], C)
#                         max_cost = max(max_cost, cost)
#                 totalLoss.append(max_cost / 0.5)
#
#                 # # 5-Approx-b
#                 # start = time()
#                 # C = fiveApprox(constraints, 0.1, PATH)
#                 # totalTime.append(time() - start)
#                 #
#                 # max_cost = 0
#                 # with open(PATH, 'r') as csvfile:
#                 #     csv_reader = csv.reader(csvfile)
#                 #     next(csv_reader)
#                 #     for row in csv_reader:
#                 #         X = [float(item) for item in row[:-1]]
#                 #         cost = evaluate([X], C)
#                 #         max_cost = max(max_cost, cost)
#                 # totalLoss.append(max_cost / 0.5)
#                 #
#                 # # '1+2√3-Approx',
#                 # start = time()
#                 # C = one_plus_two_sqrt_three(constraints, 0.1, PATH)
#                 # totalTime.append(time() - start)
#                 #
#                 # max_cost = 0
#                 # with open(PATH, 'r') as csvfile:
#                 #     csv_reader = csv.reader(csvfile)
#                 #     next(csv_reader)
#                 #     for row in csv_reader:
#                 #         X = [float(item) for item in row[:-1]]
#                 #         cost = evaluate([X], C)
#                 #         max_cost = max(max_cost, cost)
#                 #
#                 # totalLoss.append(max_cost / 0.5)
#
#                 # '3+3√3-Approx',
#                 start = time()
#                 C = three_plus_three_m(constraints, 0.1, PATH)
#                 totalTime.append(time() - start)
#
#                 max_cost = 0
#                 with open(PATH, 'r') as csvfile:
#                     csv_reader = csv.reader(csvfile)
#                     next(csv_reader)
#                     for row in csv_reader:
#                         X = [float(item) for item in row[:-1]]
#                         cost = evaluate([X], C)
#                         max_cost = max(max_cost, cost)
#
#                 totalLoss.append(max_cost / 0.5)
#                 #
#                 # # '7-Approx'
#                 # start = time()
#                 # C = sevenApprox(constraints, 0.1, PATH)
#                 # totalTime.append(time() - start)
#                 #
#                 # max_cost = 0
#                 # with open(PATH, 'r') as csvfile:
#                 #     csv_reader = csv.reader(csvfile)
#                 #     next(csv_reader)
#                 #     for row in csv_reader:
#                 #         X = [float(item) for item in row[:-1]]
#                 #         cost = evaluate([X], C)
#                 #         max_cost = max(max_cost, cost)
#                 #
#                 # totalLoss.append(max_cost / 0.5)
#                 #
#                 # # 'two pass (3-Approx)'
#                 # start = time()
#                 # C = chip(constraints, 0.1, PATH,r)
#                 # totalTime.append(time() - start)
#                 #
#                 # max_cost = 0
#                 # with open(PATH, 'r') as csvfile:
#                 #     csv_reader = csv.reader(csvfile)
#                 #     next(csv_reader)
#                 #     for row in csv_reader:
#                 #         X = [float(item) for item in row[:-1]]
#                 #         cost = evaluate([X], C)
#                 #         max_cost = max(max_cost, cost)
#                 #
#                 # totalLoss.append(max_cost / 0.5)
#                 n_star = [r] * len(totalLoss)
#                 data = {
#                     'alg': ['5-ApproxA','3+3√3-Approx'], #'1+2√3-Approx','3+3√3-Approx',,'5-ApproxB','1+2√3-Approx'
#                     'approx': totalLoss,
#                     'runtime': totalTime,
#                     '#n': n_star
#                 }
#                 print(data)
#
#                 # 创建DataFrame
#                 df = pd.DataFrame(data)
#
#                 file_exists = os.path.isfile('output/simu_klein.csv')
#                 # 将DataFrame保存为CSV文件
#                 # df.to_csv('output/simu_klein.csv',mode='a',index=False)
#                 df.to_csv('output/simu_klein.csv', mode='a', index=False, header=not file_exists)
#
#
#
# # print("Four Approx")
# Simu_approx(numIter)
#
#
#
#
# def wrapperFour(iterN):
#     # PATH = '/Users/jcq/Desktop/fair k-center/dataset/simulated/euclidean.csv'
#     # PATH1 = '/Users/jcq/Desktop/fair k-center/dataset/simulated/euclidean_classtable.txt'
#     for r in range(1900, 9900, 2000):
#
#         # PATH = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events.csv"
#         PATH = "/Users/jcq/Desktop/fair k-center/dataset/klein/klein_output_"+str(r)+".csv"
#         # df = pd.read_csv(PATH)
#         # value_counts = df['Sex'].value_counts()
#         for rr in range(10):
#             PATH1 = '/Users/jcq/Desktop/fair k-center/dataset/klein/klein_classtable_'+str(r)+'_'+str(rr)+'.txt'
#             for rounds in range(iterN):
#
#                 totalTime = []
#                 totalLoss = []
#                 constraints = [2,2]
#                 print(constraints)
#                 # with open('output_athlete.txt', 'a') as file:
#                 #     file.write(f'constraint: {constraints}\n')
#                 for i in range(iterN):
#                     start = time()
#                     # PATH1 = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events_shuffled_output" + str(i) + ".csv"
#                     # C = fiveApprox(constraints, 0.1, PATH)
#                     C = fourApprox(constraints, 0.1, PATH,PATH1)
#                     # C = three_plus_three_m(constraints, 0.1, PATH,PATH1)
#                     # C = sevenApprox(constraints, 0.1, PATH)
#                     # C = one_plus_two_sqrt_three(constraints, 0.1, PATH)
#                     # C = three_plus_three_m(constraints, 0.1, PATH, PATH1)
#                     elapse = time() - start
#                     max_cost = 0
#
#                     with open(PATH, 'r') as csvfile:
#                         csv_reader = csv.reader(csvfile)
#                         next(csv_reader)
#                         for row in csv_reader:
#                             # print(row)
#                             # group = int(group_file.readline().strip())
#                             X = [float(item) for item in row]
#                             cost = evaluate([X], C)
#                             max_cost = max(max_cost, cost)
#
#                     totalLoss.append(max_cost/0.5)
#                     totalTime.append(elapse)
#
#                 data = {
#                     'alg': ['Algorithm1', 'Algorithm2', 'Algorithm3'],
#                     'approx': [1.5, 2.0, 1.8],
#                     'runtime': [100, 200, 150],
#                     '#n': [1000, 2000, 1500]
#                 }
#
#                 # 创建DataFrame
#                 df = pd.DataFrame(data)
#
#                 # 将DataFrame保存为CSV文件
#                 df.to_csv('output.csv', index=False)
#
#                 with open('output_athlete.txt', 'a') as file:
#                     for i in range(0, 1):
#                         mean_loss = np.mean(totalLoss)
#                         print(f"Mean loss: {mean_loss}")
#                         file.write(f'cost: {totalLoss}\n')
#                         file.write(f'mean loss: {mean_loss},\n')
#
#                         mean_time = np.mean(totalTime)
#                         print(f"Mean runtime: {mean_time}")
#                         file.write(f'runtime: {totalTime}\n')
#                         file.write(f'mean runtime: {mean_time},\n')
#
# # print("Four Approx")
# # wrapperFour(numIter)
#
#
# # five Approx
# def evaluate(X, C):
#     min_distances = np.min(distance.cdist(X, np.array(C)), axis=1)
#     return max(min_distances)
#
#
# def wrapperFive(iterN):
#     PATH = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events.csv"
#     df = pd.read_csv(PATH)
#     value_counts = df['Sex'].value_counts()
#
#     for rounds in range(iterN):
#         totalTime = []
#         totalLoss = []
#         constraints = [math.ceil(x * (rounds + 1) * percentEachGroup) for x in value_counts.tolist()]
#         print(constraints)
#         with open('output_athlete.txt', 'a') as file:
#             file.write(f'constraint: {constraints}\n')
#         for i in range(iterN):
#             start = time()
#             PATH1 = "/Users/jcq/Desktop/myPaper/first/dataset/athlete_events_shuffled_output" + str(i) + ".csv"
#             C = fiveApprox(constraints, 0.1, PATH1)
#             max_cost = 0
#             with open(PATH, 'r') as csvfile:
#                 csv_reader = csv.reader(csvfile)
#                 next(csv_reader)
#                 for row in csv_reader:
#                     X = [float(item) for item in row[:]]
#                     cost = evaluate([X], C)
#                     max_cost = max(max_cost, cost)
#             elapse = time() - start
#             totalLoss.append(max_cost)
#             totalTime.append(elapse)
#
#         with open('output_athlete.txt', 'a') as file:
#             for i in range(0, 1):
#                 mean_loss = np.mean(totalLoss)
#                 print(f"Average loss: {mean_loss}")
#                 file.write(f'cost: {totalLoss}\n')
#                 file.write(f'Average loss: {mean_loss},\n')
#
#                 mean_time = np.mean(totalTime)
#                 print(f"Average runtime: {mean_time}")
#                 file.write(f'runtime: {totalTime}\n')
#                 file.write(f'Average runtime: {mean_time},\n')
#
#
# # print("Five Approx")
# # wrapperFive(numIter)
#
# '''
# Load the data from the npz file and set up the constraint vector to make sure the representation of each group
# in the chosen centers to be approximately equal
# '''
# #
# # with np.load(PATH) as data:
# #     column1 = data['x']  # 用具体的数组键名替换 'column1_name'
# #     column2 = data['y']  # 用具体的数组键名替换 'column2_name'
# #
# # # 生成一个随机排列的索引数组
# # indices = np.arange(column1.shape[0])
# # np.random.shuffle(indices)
# #
# # # 使用随机索引数组重新排序原始数据列
# # X = column1[indices]
# # classTable = column2[indices]
# #
#
# # data = np.load(PATH)
# # X = data['x']
#
# # # print(X.shape[1])
# # # classTable = data['y']
# # _, count = np.unique(classTable, return_counts=True)
# # # constraints = np.array([int(np.ceil(c * percentEachGroup)) for c in count])
# # # constraints = np.array([1, 1])
# # N = X.shape[0]
#
# # distances = pdist(X)
# # distances = np.around(distances, decimals=1)
# # distances = np.unique(distances)
# # # sorted_items = np.sort(np.unique(distances))
# # 5-approximation
# # print("Jones")
# # result = []
# # # for i in range(1, 2):
# # wrapper(numIter)
#
#
# #
# # 5-approximaiton
# # print("Kleindessner")
# # result = []
# # for i in range(1, 2):
# #     constraints = np.array([int(np.ceil(c * percentEachGroup) * i) for c in count])
# #     # constraints_list = np.array([x * i for x in constraints])
# #     objective, runtime = wrapper(numIter, fairKcenter, X, classTable, constraints)
# #     result += [np.mean(objective), np.std(objective, ddof=0)]
# # for i in range(0, 1):
# #     print(result[i * 2], ", ", end='')
# # print()
# # for i in range(0, 1):
# #     print(runtime[i * 2], ", ", end='')
# # print()
# # constraints = np.array([int(np.ceil(c * percentEachGroup) * i) for c in count])
# #
# # csv_filename = '/Users/jcq/Desktop/10.17_all_Doc/OK/MyPapers/tkdd_fair/clustering/dataset/student_sex.csv'
# # # 打开 csv 文件
# # with open(csv_filename, 'r') as csvfile:
# #     csv_reader = csv.reader(csvfile)
# #     Gamma_init_X = next(csv_reader)
# #
# #     # 逐行读取并打印每一行的内容
# #     for row in csv_reader:
# #         Y = row[-1]
# #         X = row[:-1]
# #         fiveApprox(Gamma_init_X, X, Y, constraints, epsilon=0.1, metric='euclidean')
# #         print(row)
# #
# #         print(Y)
# #         print(X)
#
#
# '''
# distances = pdist(X)
# distances = np.around(distances, decimals=4)
# distances = np.unique(distances)
# sorted_items = np.sort(np.unique(distances))
# # 7-approximaiton
#
# print("Our sevenApprox")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, sevenApprox, X, classTable, constraints_list, sorted_items)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
# #  heuristicA
# print("HeuristicA")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, HeuristicA, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# # 3-approximation
# print("Jones")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, fairKcenter, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
#     # print(np.mean(objective), ", ")
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
# # 3-approximation + heuristicB
# # objective, runtime = wrapper(numIter, fairKcenterPlusHeuristicB, X, classTable, constraints)
# # print("fairKcenterPlusHeuristicB has mean objective value", np.mean(objective), "and", np.mean(runtime), "seconds runtime over",
# #       numIter, "runs")
#
# #  heuristicA
# print("HeuristicA")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, HeuristicA, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# #  heuristicB
# print("HeuristicB")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, HeuristicB, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# #  heuristicC
# print("HeuristicC")
# result = []
# for i in range(1, 11):
#     constraints_list = [x * i for x in constraints]
#     objective, runtime = wrapper(numIter, HeuristicC, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# # 5-approximaiton
# print("Kleindessner")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, Kleindessner, X, classTable, constraints_list)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# # our 5-approximation
# # objective, runtime = wrapper(numIter, OurAlg, X, classTable, constraints)
# # print("we algorithm has mean objective value", np.mean(objective), "and", np.mean(runtime),
# #       "seconds runtime over", numIter, "runs")
#
# distances = pdist(X)
# distances = np.around(distances, decimals=4)
# distances = np.unique(distances)
# sorted_items = np.sort(np.unique(distances))
#
# # 7-approximaiton
# print("Our sevenApprox")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, sevenApprox, X, classTable, constraints_list, sorted_items)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
#
# # our 3-approximation
# print("Our threeApprox")
# result = []
# for i in range(1, 11):
#     constraints_list = np.array([x * i for x in constraints])
#     objective, runtime = wrapper(numIter, threeApprox, X, classTable, constraints_list, sorted_items)
#     result += [np.mean(objective), np.std(objective, ddof=0)]
# for i in range(0, 10):
#     print(result[i * 2], ", ", end='')
# print()
# for i in range(0, 10):
#     print(result[i * 2 + 1], ", ", end='')
# print()
# '''
# #
# # # 3-approximation
# # print("Jones:",end="")
# # result = []
# # objective, runtime = wrapper(numIter, fairKcenter, X, classTable, constraints)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# #
# # # 3-approximation + heuristicB
# # # objective, runtime = wrapper(numIter, fairKcenterPlusHeuristicB, X, classTable, constraints)
# # # print("fairKcenterPlusHeuristicB has mean objective value", np.mean(objective), "and", np.mean(runtime), "seconds runtime over",
# # #       numIter, "runs")
# #
# # # #  heuristicA
# # print("H_A:",end="")
# # result = []
# # objective, runtime = wrapper(numIter, HeuristicA, X, classTable, constraints)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# #
# #
# # # #  heuristicB
# # print("H_B:",end="")
# # result = []
# # objective, runtime = wrapper(numIter, HeuristicB, X, classTable, constraints)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# #
# #
# # # #  heuristicC
# # print("H_C:",end="")
# # result = []
# # objective, runtime = wrapper(numIter, HeuristicC, X, classTable, constraints)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# #
# # #
# # # # 5-approximaiton
# # print("Kleindessner:",end="")
# # result = []
# # objective, runtime = wrapper(numIter, Kleindessner, X, classTable, constraints)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# # #
# #
# # distances = pdist(X)
# # distances = np.around(distances, decimals=4)
# # distances = np.unique(distances)
# # sorted_items = np.sort(np.unique(distances))
# #
# # # # our 7-approximation
# # # print("sevenApprox")
# # result = []
# # objective, runtime = wrapper(numIter, sevenApprox, X, classTable, constraints, sorted_items)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
# #
# #
# #
# # # # our 3-approximation
# # # print("threeApprox")
# # result = []
# # objective, runtime = wrapper(numIter, threeApprox, X, classTable, constraints, sorted_items)
# # result += [np.mean(objective), np.std(objective, ddof=0)]
# # print(np.mean(runtime), ", ")
