import mediapipe as mp
print('mediapipe module:', mp)
print('mp.__file__:', getattr(mp,'__file__',None))
print('mp.__version__:', getattr(mp,'__version__',None))
print('has tasks:', hasattr(mp,'tasks'))
try:
    import mediapipe.tasks as tasks
    print('mediapipe.tasks loaded, members:', [m for m in dir(tasks) if not m.startswith('_')])
except Exception as e:
    print('import mediapipe.tasks failed:', e)
try:
    import mediapipe.tasks.python as tasks_py
    print('mediapipe.tasks.python members:', [m for m in dir(tasks_py) if not m.startswith('_')])
    import mediapipe.tasks.python.vision as vision
    print('mediapipe.tasks.python.vision members:', [m for m in dir(vision) if not m.startswith('_')])
except Exception as e:
    print('error inspecting tasks.python:', e)
