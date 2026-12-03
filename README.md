# Advent of Code Python Solutions

A comprehensive solution runner for [Advent of Code](https://adventofcode.com/) challenges with performance tracking, automated submission, and statistics generation.

## ✨ Features

- 🎄 **Solution Runner**: Execute AOC solutions with timing and error handling
- 📊 **Performance Tracking**: Track execution times and compare with previous runs  
- 🚀 **Auto Submission**: Submit answers directly to AOC with smart timeout handling
- 📈 **Statistics**: Generate comprehensive stats tables from tracked data
- 🎯 **Sample Input Support**: Test with sample data or custom input strings
- 🎬 **Algorithm Animations**: Interactive 3D visualizations with matplotlib and GIF export capabilities
- 📝 **Template Generation**: Auto-create solution templates for new problems
- 🎨 **Colorized Output**: Beautiful terminal output with progress indicators

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Session Cookie**
   - Get your session cookie from AOC website  
   - Save it in `session_cookie.txt`

3. **Run a Solution**
   ```bash
   python main.py 2025 1
   ```

**Need more details?** Check the [Installation & Setup Guide](docs/setup.md) for comprehensive instructions.

## 📖 Documentation

- **[📋 Installation & Setup](docs/setup.md)** - Detailed setup instructions
- **[⌨️ CLI Reference](docs/cli-reference.md)** - Complete command-line documentation  
- **[✍️ Solution Writing Guide](docs/solution-guide.md)** - How to write effective solutions
- **[📊 Performance Tracking](docs/tracking.md)** - Understanding the tracking system
- **[🏃 Benchmarking](docs/benchmarking.md)** - Performance analysis tools
- **[🎬 Algorithm Animations](docs/animation.md)** - Create and export animated visualizations
- **[📈 Statistics](docs/statistics.md)** - Statistics generation and analysis
- **[📝 Markdown Generation](docs/markdown-generation.md)** - Auto-generate documentation from benchmarks
- **[🏗️ Project Structure](docs/project-structure.md)** - Understanding the codebase

## 💡 Quick Examples

```bash
# Run both parts for day 1 of 2025
python main.py 2025 1

# Test with sample input
python main.py 2025 1 --sample

# Submit answer to AOC  
python main.py 2025 1 --submit

# Show run history
python main.py 2025 1 --history

# Interactive 3D animation (if available)
python main.py 2025 8 --animation --sample

# Export 3D animation as GIF
python main.py animation 2025 8 --sample --export-gif my_3d_animation.gif

# Benchmark and auto-update documentation
python main.py 2025 1 --benchmark --benchmark-publish

# Update all documentation files
python main.py --update-markdown --markdown-all
```

**See more examples in the [CLI Reference](docs/cli-reference.md)**

<!-- STATS_START -->
## 🎄 Solutions Overview

| Year                           | Stars | Problems | Runs | Success Rate | Avg Time | Fastest | Slowest |
|:-------------------------------|------:|---------:|-----:|-------------:|---------:|--------:|--------:|
| [2026](./docs/2026-results.md) |     6 |        6 |  127 |        94.5% |   30.9ms |   0.1ms | 168.2ms |
| [2025](./docs/2025-results.md) |    24 |       23 |  532 |        98.1% |  281.1ms |   0.1ms |   7.88s |
| [2024](./docs/2024-results.md) |    50 |        1 |   30 |       100.0% |    1.3μs |   0.3μs |   4.6μs |
| [2023](./docs/2023-results.md) |    50 |       15 |  560 |        83.9% |   27.1ms |   0.4μs | 712.2ms |
| [2022](./docs/2022-results.md) |    50 |        1 |   30 |       100.0% |    1.6μs |   0.3μs |   3.3μs |
| [2021](./docs/2021-results.md) |     6 |        6 |  210 |        85.7% |    0.7ms |   0.2ms |   3.3ms |
| [2018](./docs/2018-results.md) |    49 |       49 |  578 |       100.0% |  402.8ms |   9.4μs |   6.59s |
| [2017](./docs/2017-results.md) |    49 |       49 | 1195 |        89.8% |  669.4ms |  19.5μs |   8.36s |
| [2016](./docs/2016-results.md) |    50 |       49 | 2060 |        98.8% |    1.48s |   0.4μs |  28.77s |
| [2015](./docs/2015-results.md) |    50 |       49 | 2060 |        95.6% |  353.7ms |   1.6μs |  11.54s |

### Overall Totals
- ⭐ **Total Stars**: 386
- 🧩 **Total Problems Solved**: 248
- 🏃 **Total Runs**: 7382 (94.9% success)
- ⚡ **Average Time**: 689.3ms
- 🚀 **Fastest Time**: 0.3μs
- 🐌 **Slowest Time**: 28.77s

*Last updated: 2026-12-03 08:07:49*
<!-- STATS_END -->

## 📋 Requirements

- Python 3.7+
- `requests` (for AOC communication)
- `matplotlib` (for 3D animations)
- `Pillow` (for GIF export)
- `colorama` (optional, for colored output)

## 📄 License

This project is for educational purposes. Please respect Advent of Code's [terms of service](https://adventofcode.com/about).
