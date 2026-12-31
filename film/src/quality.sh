for mode in all credits;do
 path=../output/episode-01/The-Last-Verdict-E01
 if [ $mode = credits ]; then path=$path-Clean;fi
 while ! grep -q progress=end cache/$mode.log 2>/dev/null;do sleep 6;done
 PYTHONPATH=../openmontage ../openmontage/.venv/bin/python src/check.py "$path.mp4"
 ffmpeg -hide_banner -i "$path.mp4" -vn -af ebur128=peak=true -f null - 2>&1 |tail -14
 python3 src/check_video.py "$path.mp4" "$mode"
done
