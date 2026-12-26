from audio import play_sound
import curses
import time

def render(screen,lane1, lane2, lane3, lane4,bpm,totalnotes):
	screen.nodelay(True)
	start_time = time.time()
	height, width = screen.getmaxyx()
	lanes = (lane1, lane2, lane3, lane4)
	lane_width = 3
	lane_gap = 4
	total_width = 4 * lane_width + 3 * lane_gap
	start_x = (width - total_width) // 2
	beat_time = 60 / bpm
	travel_time = (height-2) * beat_time /16
	for current_lane in (lane1, lane2, lane3, lane4):
		current_lane.timings = [t + travel_time for t in current_lane.timings]
	lane_positions = (start_x, start_x + 7,start_x + 14,start_x + 21)
	missed=0
	scored=0
	while True:
		screen.erase()
		game_time = time.time() - start_time 
		while True:
			key = screen.getch()
			current_lane=None
			if key == ord(lane1.key):
				current_lane = lane1
				play_sound('crash2')
			if key == ord(lane2.key):
				current_lane = lane2
				play_sound('snare4')
			if key == ord(lane3.key):
				current_lane = lane3
				play_sound('kick3')
			if key == ord(lane4.key):
				current_lane = lane4
				play_sound('hat2')
			if current_lane is not None:
				if current_lane.remove_scored(game_time):
					scored+=1
			if key == -1:
				break

		for current_lane in (lane1, lane2, lane3, lane4):
			if current_lane.remove_missed(game_time):
				missed+=1

		for timing in lane1.timings:
			spawn_time = timing - travel_time
			if spawn_time <= game_time <= timing:
				y = (game_time - spawn_time) / (beat_time / 16)
				screen.addstr(int(y), lane_positions[0], "■■■")

		for timing in lane2.timings:
			spawn_time = timing - travel_time
			if spawn_time <= game_time <= timing:
				y = (game_time - spawn_time) / (beat_time / 16)
				screen.addstr(int(y), lane_positions[1], "■■■")

		for timing in lane3.timings:
			spawn_time = timing - travel_time
			if spawn_time <= game_time <= timing:
				y = (game_time - spawn_time) / (beat_time / 16)
				screen.addstr(int(y), lane_positions[2], "■■■")
		for timing in lane4.timings:
			spawn_time = timing - travel_time
			if spawn_time <= game_time <= timing:
				y = (game_time - spawn_time) / (beat_time / 16)
				screen.addstr(int(y), lane_positions[3], "■■■")

		screen.addstr(1,1,f'Missed {missed}')
		screen.addstr(2,1,f'Scored {scored}')
		screen.addstr(3,1,f'Progress {missed+scored}/{totalnotes}')
		screen.addstr(height-1,width//2-12,f'_{lane1.key}_    _{lane2.key}_    _{lane3.key}_   _{lane4.key}_ ')
		screen.refresh()
		time.sleep(1/30)
		if not lane1.timings and not lane2.timings and not lane3.timings and not lane4.timings:
			screen.erase()
			screen.addstr(height//2,width//2-18,f'Scored {scored} Missed {missed}')
			screen.refresh()
			time.sleep(5)
			break
