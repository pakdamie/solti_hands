import pandas as pd
from src.retrieve_centroid import retrieve_centroid

path_training_data = "hand_data/obj_train_data/"
centroids_list = retrieve_centroid(path_training_data)
centroids_df = pd.DataFrame(centroids_list, columns=["frame_num", "x_coord", "y_coord", "hand"])

centroids_df.to_csv("centroids.csv")
