import random
score=0
MOVE_INCR = 20
food_position = (400, 100)
direction = "Right"
snake_positions = [(100, 100), (80, 100), (60, 100)]
is_paused = False

def setup():
    size(600, 600)
    frameRate(12)
    
def draw():
    global snake_positions, food_position, score, is_paused, MOVE_INCR, direction
    
    if keyPressed==True:
        if key==CODED:
            print(key)
            is_paused=False
    
    if is_paused:
        background(0)

        food_position = (400, 100)

        direction = "Right"
        snake_positions = [(100, 100), (80, 100), (60, 100)]

        fill(0, 255, 0)
        for position in snake_positions:
            rect(position[0], position[1], 19, 19)
    
        fill(200, 10, 70)
        rect(food_position[0], food_position[1], 19, 19)

        textSize(100);
        
        #text("Game Over", 40, 120); 
        
        fill(0, 408, 612);
        text("Game Over", 40, 240);
        
        fill(0, 408, 612, 204);
        text("Score is " + str(score), 40, 360);
        
    else:
        background(0)
        fill(0, 255, 0)
        for position in snake_positions:
            rect(position[0], position[1], 19, 19)
    
        fill(200, 10, 70)
        rect(food_position[0], food_position[1], 19, 19)
        
        head_x, head_y = snake_positions[0]
        
        if (head_x, head_y) in snake_positions[1:] or head_x<0 or head_x>=width or head_y<0 or head_y>=height:
            print("HEYY")
            is_paused=True
        
        head_pos = snake_positions[0]
        if head_pos==food_position:
            score+=1
            snake_positions.append(snake_positions[-1])
            food_position = new_food_position()

        if direction=="Right":
            new_head_pos = (head_pos[0]+MOVE_INCR, head_pos[1])
 
        elif direction=="Left":
            new_head_pos = (head_pos[0]-MOVE_INCR, head_pos[1])  
    
        elif direction=="Up":
            new_head_pos = (head_pos[0],-MOVE_INCR+head_pos[1])   
        elif direction=="Down":
            new_head_pos = (head_pos[0],+MOVE_INCR+head_pos[1]) 
        
        snake_positions = [new_head_pos]+snake_positions[:-1]
        


    
def keyPressed():
    global direction, is_paused,score
    all_directions = ["Up", "Down", "Left", "Right"]
    new_direction = direction
    if is_paused:
        score=0
        is_paused=False
    if key==CODED:
        if keyCode==UP:
            new_direction="Up"
        elif keyCode==DOWN:
            new_direction="Down"
        elif keyCode==RIGHT:
            new_direction = "Right"
        elif keyCode==LEFT:
            new_direction="Left"
    opposites = ({"Up", "Down"},{"Left", "Right"})
    if new_direction in all_directions and {new_direction, direction} not in opposites:
        direction = new_direction
            
            
def new_food_position():
    global snake_positions, MOVE_INCR
    while True:
        x = MOVE_INCR*random.randint(1, 29)
        y = MOVE_INCR*random.randint(3, 29)
        if (x, y) not in snake_positions:
            return (x, y)            
            
            
            
