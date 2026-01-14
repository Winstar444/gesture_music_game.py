import mediapipe as mp
print('mediapipe file:', getattr(mp, '__file__', None))
print('version:', getattr(mp, '__version__', None))
print('has solutions:', hasattr(mp, 'solutions'))
print('top-level members:', [m for m in dir(mp) if not m.startswith('_')])
try:
    import mediapipe.tasks as t
    print('mediapipe.tasks members:', dir(t)[:200])
except Exception as e:
    print('could not import mediapipe.tasks:', e)
try:
    import mediapipe.tasks.vision as v
    print('mediapipe.tasks.vision members:', dir(v)[:200])
    try:
        import mediapipe.tasks.vision.hand_landmarker as hl
        print('hand_landmarker members:', dir(hl)[:200])
    except Exception as e:
        print('could not import hand_landmarker submodule:', e)
except Exception as e:
    print('could not import mediapipe.tasks.vision:', e)
