## RPI -> Arduino Commands

Website: https://siytek.com/arduino-cli-raspberry-pi/

Create New Sketch
```
arduino-cli sketch new <NAME>
```

Searching for board
```
arduino-cli board list
arduino-cli board listall
```

Updating Cores
```
arduino-cli core update-index
```

Compile sketch
```
arduino-cli compile --fqbn <fqbn> <sketch>
```

Flash
```
arduino-cli upload -p <port> --fqbn <fqbn> <sketch>
```

Adding Libraries
```
arduino-cli lib search <library>
arduino-cli lib install <library>
```
