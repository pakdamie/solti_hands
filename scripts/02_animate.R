library(ggplot2)
library(gganimate)
library(magick)

centroid_df <- read.csv("centroids.csv")

anim <- ggplot(centroid_df, 
  aes(x = x_coord * 480, y = y_coord * 360, color = hand, group = hand)) +
  geom_path(size = 1.2, alpha = 1) +         # trajectory line
  geom_point(size = 3) +                     # moving point
  theme_minimal() +
  scale_color_manual(values = c("#20fafa","#fa2044"))+
  transition_reveal(along = frame_num)   +
  ease_aes('elastic-in-out')  +
  theme_void() + 
  theme(
    panel.background = element_rect(fill='transparent'),
    plot.background = element_rect(fill='transparent', color=NA),
    panel.grid.major = element_blank(),
    panel.grid.minor = element_blank(),
    legend.position = 'none') 


animate(
  anim,
  nframes = 1260,
  duration = 42,
  width = 480,
  height = 360,
  renderer = gifski_renderer("hand_trajectory.gif")
)
