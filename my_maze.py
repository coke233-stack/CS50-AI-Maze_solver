# 参照例程复现的maze—solver代码
# 首先定义节点 节点具有父节点、行为、目前坐标这几个属性和行为
import sys
from PIL import Image,ImageDraw

class Node(object):
    def __init__(self,state,parent,action):
        self.state=state
        self.parent=parent
        self.action=action

# 堆结构前沿定义
class StackFrontier(object):
    def __init__(self):
        self.frontier = []
    def add(self,node):
        self.frontier.append(node)
    def contains(self,state):
        return any(node.state == state for node in self.frontier)
    def empty(self):
        return len(self.frontier) == 0
    def remove(self):
        if self.empty():
            raise Exception("Empty Stack")
        else:
            node = self.frontier[-1]
            self.frontier = self.frontier[:-1]
            return node

# 栈结构前沿
class QueueFrontier(StackFrontier):
    def remove(self):
        if self.empty():
            raise Exception("Empty Queue")
        else:
            node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node

# 继续开始处理迷宫针对迷宫的txt文件 将其转化为二维的数组
# 需要实现读取文本、检查起点和终点、计算这个矩阵的一个尺寸、墙壁矩阵、记录起点和终点
class Maze(object):
    def __init__(self,filename):
        self.filename=filename
        with open(filename,'r') as f:
            contents = f.read()

        if contents.count("A") != 1:
            raise Exception("Invalid Maze has no start or has too much start")

        if contents.count("B") != 1:
            raise Exception("Invalid Maze has no end or has too much end")

        contents = contents.splitlines()
        self.length = len(contents)
        self.width = max(len(line) for line in contents)

        # 接下来考虑墙壁转换为1,0的标记的布尔矩阵，暴力搜索直接
        self.walls = []
        for i in range(0,self.length):
            row = []
            for j in range(0,self.width):
                if contents[i][j] == "A":
                    self.start = (i,j)
                    row.append(False)
                elif contents[i][j] == "B":
                    self.end = (i,j)
                    row.append(False)
                elif contents[i][j] == " ":
                    row.append(False)
                else:
                    row.append(True)
            self.walls.append(row)
    # 状态的一个迁移的函数，和这个点位选择的搜索函数分开
    def neighbors(self,state):

        row,col = state

        candidates = [
            ("up",(row-1,col)),
            ("down",(row+1,col)),
            ("left",(row,col-1)),
            ("right",(row,col+1)),
        ]

        result = []
        for action,(r,c) in candidates:
            if (
                0<=r<self.length
                and 0<=c<self.width
                and not self.walls[r][c]
            ):
                result.append((action,(r,c)))
        return result

    # solve函数
    def solve(self, algorithm):
        self.visited_num = 0
        self.algorithm = algorithm
        # 创建初始节点
        start = Node(
            state = self.start,
            parent = None,
            action = None
        )
        # dfs就是stack bfs就是queue
        if algorithm == "BFS":
            frontier = QueueFrontier()
            frontier.add(start)
        elif algorithm == "DFS":
            frontier = StackFrontier()
            frontier.add(start)

        self.visited = set()

        while True:
            if frontier.empty():
                raise Exception("No solution")
            node = frontier.remove()
            self.visited_num += 1
            # 找到到达中终点的路径后就一直回溯就可以了
            if node.state == self.end:
                actions = []
                cells = []
                while node.parent is not None:
                    actions.append(node.action)
                    cells.append(node.state)
                    node = node.parent
                actions.reverse()
                cells.reverse()
                self.solution = (actions,cells)
                return
            self.visited.add(node.state)
            # 搜索过程，不断地对前沿进行操作
            for action,state in self.neighbors(node.state):
                if(
                    not frontier.contains(state)
                    and state not in self.visited
                ):

                    child = Node(
                        state = state,
                        parent = node,
                        action = action
                    )

                    frontier.add(child)

    def print_solution(self):
        actions,cells = self.solution
        path = set(cells)
        for i in range(self.length):
            for j in range(self.width):
                if (i,j) == self.start:
                    print("A",end=" ")
                elif (i,j) == self.end:
                    print("B",end=" ")
                elif self.walls[i][j]:
                    print("#",end=" ")
                elif (i,j) in path:
                    print("*",end=" ")
                else:
                    print(" ",end=" ")
            print()
        print("State visited:",self.visited_num)
        print("path length:",len(path))
        return

    def output_image(self,filename = "my_maze.png"):
        cell_size = 50
        margin = 2
        width = self.width*cell_size
        height = self.length*cell_size
        img = Image.new("RGB",(width,height),"white")
        draw = ImageDraw.Draw(img)
        _, cells = self.solution
        solution = set(cells)
        for i in range(self.length):
            for j in range(self.width):
                x0 = j*cell_size
                y0 = i*cell_size
                x1 = x0+cell_size
                y1 = y0+cell_size

                color = (255,255,255)
                if self.walls[i][j]:
                    color = (0,0,0)
                elif(
                    hasattr(self,"visited")
                    and (i,j) in self.visited
                ):
                    color = (255,165,0)
                if (i,j) in solution:
                    color = (255,255,0)
                if (i,j) == self.start:
                    color = (255,0,0)
                if (i,j) == self.end:
                    color = (0,0,255)
                draw.rectangle((x0+margin,y0+margin,x1-margin,y1-margin), fill=color)
        img.save(filename)
        print(f"image saved at {filename}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python my_maze.py filename algorithm")
    maze = Maze(sys.argv[1])
    maze.solve(sys.argv[2])
    maze.print_solution()
    maze.output_image(sys.argv[1]+sys.argv[2]+"-image.png")








