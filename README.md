# Move LRC with Audio

MusicBrainz Picard 3 插件。保存音频并改变其路径时，插件会查找源目录中同名的 `.lrc` 文件，按音频的实际目标路径移动和重命名歌词。例如 `待整理/旧歌名.flac` 保存为 `音乐/专辑/01 - 新歌名.flac` 时，`待整理/旧歌名.lrc` 会变为 `音乐/专辑/01 - 新歌名.lrc`。

仅重命名或仅移动音频时也会同步歌词。匹配源目录中扩展名为小写 `.lrc` 的同名普通文件。若目标歌词已存在，则保留两份歌词，并在 Picard 日志中记录警告。

## 在 Flatpak 版 Picard 中安装

1. 打开 Picard，在「选项 → 插件」中选择「安装插件」，切换到本地目录标签页，选择项目根目录 `picard-move-lrc`，并启用「不使用 Git」后确认安装。
2. 确认插件列表中的 **Move LRC with Audio** 已启用。
3. 按需要启用「保存时重命名文件」和「保存时移动文件」。若 Picard 的「移动附加文件」规则会匹配歌词，请移除相应规则，例如 `*.lrc`，以免 Picard 提前整批搬走歌词。

也可以在本项目目录下，通过 Flatpak 自带的命令行安装。请先退出 Picard，再运行以下命令，然后重新打开 Picard。

```sh
flatpak run --command=picard-cli org.musicbrainz.Picard plugins install --no-git "$PWD"
```

Picard 从项目根目录加载本地插件，请保留该目录。音乐的源目录和目标目录须在 Picard 的 Flatpak 沙箱内可读写。
