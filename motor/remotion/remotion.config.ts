import { Config } from "@remotion/cli/config";

// Vertical 9:16, 30 fps. three.js necesita WebGL en el render: lo activamos.
Config.setChromiumOpenGlRenderer("angle");
Config.setVideoImageFormat("jpeg");
Config.setConcurrency(1); // 3D pesado; súbelo si hay RAM/GPU de sobra
Config.setCodec("h264");
Config.setPixelFormat("yuv420p");
Config.overrideWebpackConfig((c) => c);
