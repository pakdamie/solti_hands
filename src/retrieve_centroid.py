import os

def retrieve_centroid(path_name):
    """Extract centroid coordinates from all files in a directory."""
    # list files in folder
    centroid_list = []

    files = sorted(
        f for f in os.listdir(path_name)
        if os.path.isfile(os.path.join(path_name, f))
    )

    for frame_num, filename in enumerate(files):        
        full_path = os.path.join(path_name, filename)  # create full path
        try:
            with open(full_path, "r") as f:
                lines = f.readlines()  # read all lines from this file
        except (FileNotFoundError, PermissionError) as e:
            print(f"Skipping {filename}: {e}")
            continue

        #Each frame has two lines (two hands), we want to pull out the 
        #second and third coordinates (x,y centroids)
        for hand in range(0,2):
            hand_centroids = lines[hand].split()          # splits by whitespace
            hand_x_coords = float(hand_centroids[1])  
            hand_y_coords = float(hand_centroids[2])  
            hand_y_coords_plot = 1 - hand_y_coords


            if hand == 0:
                side = "right"
            else:
                side = "left"
            centroid_list.append([frame_num,hand_x_coords, hand_y_coords_plot, side])
    


        
    return(centroid_list)


