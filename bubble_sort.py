"""冒泡排序算法实现。"""


def bubble_sort(items):
    """对列表进行冒泡排序，返回一个新的升序列表（不修改原列表）。

    时间复杂度：最好 O(n)（已排序时提前结束），平均/最坏 O(n^2)
    空间复杂度：O(n)（复制了一份输入）
    """
    arr = list(items)
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        # 每一轮把最大的元素“冒泡”到末尾
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:  # 本轮没有交换，说明已经有序
            break
    return arr


if __name__ == "__main__":
    print(bubble_sort([5, 2, 9, 1, 5, 6]))
