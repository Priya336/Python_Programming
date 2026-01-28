from collections import deque
class State:
    def __init__(self,initial_state,x,y,d):
        self.state=initial_state
        self.x=x
        self.y=y
        self.d=d

X=[-1,1,0,0]
Y=[0,0,1,-1]
 
# For printing a State
def print_state(initial_state):
    for i in  range(3):
        for j in range(3):
            print(initial_state[i][j],end="")
        print(" ")

# for checking whether the state is valid or not before adding
def is_valid(x,y):
    if(x>=0 and x<=2 and y>=0 and y<=2):
        return True
    else:
        return False

#checking for goal state
def is_goal_state(state):
    goal=[[1,2,3],[4,5,6],[7,8,0]]
    return goal==state 
   
# implementation of the main code to solve the puzzel
def puzzel_solve_dfs(state,x,y):
    q=deque()
    visited=set()
    q.append(State(state,x,y,0))
    visited.add(tuple(map(tuple,state)))
    
    while  q:
        print("Hello")
        curr=q.popleft()
        curr_state=curr.state
        x_curr=curr.x
        y_curr=curr.y
        d=curr.d
        if(is_goal_state(curr_state)):
            print(f"Reached Goal State in depth  {d}")
            return 
        for i in range(4):
            x_next=x_curr+X[i]
            y_next=y_curr+Y[i]
            if(is_valid(x_next,y_next)):
                s=curr_state
                a=curr_state[x_next][y_next]
                s[x_next][y_next]=curr_state[x_curr][y_curr]
                s[x_curr][y_curr]=a 
                if tuple(map(tuple,s)) not in visited :
                    print_state(s)
                    visited.add(tuple(map(tuple,s)))
                    q.append(State(s,x_next,y_next,d+1))
    print("Not reached Goal State")



if __name__=='__main__':
    initial_state=[[1,2,3],[6,7,8],[4,5,0]]
    print("Starting_state")
    print_state(initial_state)
    x=2
    y=2
    puzzel_solve_dfs(initial_state,x,y)