-- Kế thừa toàn bộ cấu hình SLAM 2D đang chạy tốt
include "cartographer_2d.lua"

-- Bật chế độ pure localization (định vị trên map đã có)
TRAJECTORY_BUILDER.pure_localization = true

-- Tăng tần suất tối ưu hoá một chút cho mượt
POSE_GRAPH.optimize_every_n_nodes = 20

return options

