# Read Me
This is repository created to host about Note Drone app

## Progressions and Scales

The full reference is served at `/progressions-and-scales.html` when deployed. Its source is
`Progressions-and-Scales.md`; regenerate the static page after changing the Markdown:

```sh
python3 -m pip install -r requirements.txt
python3 generate_progressions.py
python3 -m unittest test_generate_progressions
```

Commit the source and generated `public/progressions-and-scales.html` together.
