# Poetry Explorer
# Joshua Armendariz

An elegant, single-page reading canvas built for the PoetryDB API challenge. This application focuses entirely on typographic readability and layout preservation of historic manuscripts, converting raw archive payloads into a focused reading room.

## Technical Stack & Architectural Choices

- **Backend Framework:** FastAPI (Python) - Selected for ultra-low execution overhead, rapid async processing, and native integration with modern asynchronous HTTP clients.
- **Frontend Architecture:** HTMX - Implemented to achieve single-page application behaviors without JavaScript build complexities or virtual DOM state management overhead. All views swap dynamically into the core canvas container.
- **Design System:** Tailwind CSS - Employed to create a utility-first typographic layout grid with precise control over structural spacing, responsive dimensions, and line tracking.
- **Template Engine:** Jinja2 - Handles dynamic content rendering, safe character tracking calculations, and layout hierarchy decisions on the server side.

## Core Features Implemented

- **Index Exploration & Search:** Full capability to lookup classic text entries by either Author or Title using an interactive frontend dashboard.
- **Alphabetized Results Feed:** Automated server-side sorting that standardizes raw API payloads into a predictable alphabetical index before compiling the HTML layout.
- **Complete Reading Detail View:** Comprehensive canvas rendering that displays title records, author credits, verified line metrics, and exact stanza text distributions.

## Additional Experience & Performance Enhancements

### 1. Efficient API Footprint (In-Memory Runtime Cache)
To combat the frequent latency lag and server bottlenecks of the public PoetryDB endpoint, an asynchronous dictionary cache sits on the application state layer. Once an index query or specific manuscript loads successfully, the data caches into application memory. Subsequent requests pull instantly in under 2 milliseconds, dramatically optimizing performance during back-and-forth review navigation.

### 2. Guarded Layout Typographic Scaling (Character-Width Aware)
To prevent horizontal text wrapping from shattering the intentional line composition of classic poetry, a dual-parameter algorithmic check analyzes lines at runtime. The application counts both total vertical lines and the exact string character width of the widest verse. The layout dynamically adapts across 4 distinct text sizing tiers to keep extensive verses unbroken on standard viewports.

### 3. Contextual Search-Aware Pagination Navigation
The details panel tracks index boundaries dynamically. When a poem is selected out of a list, the navigation block calculates positions to automatically hide boundary actions (such as removing Previous Poem on index zero) and renders a centralized search-state recovery button that restores search query lists with no network delays.

### 4. Random Discovery Channel
An isolated sidebar utility that fetches arbitrary single items from the archive database, operating completely outside normal search indexes with explicit pagination safety omissions.

### 5. Intentional Visual Polish & Interaction States
- **Top-Panel Progress Indicator:** A high-visibility progress bar anchored to the top container edge that flashes during active async HTMX network cycles.
- **Negative-Margin Hover Transitions:** List results expand into responsive card containers upon pointer hovering using layout offsets, making choices highly scannable without breaking grid lines.
- **Dimensional Canvas Separation:** The main viewport features a heavy 45px layered drop shadow combined with a 24px left vertical rounding curve, lifting the reading space cleanly above the sidebar control drawer.

## Local Installation & Initialization

1. Ensure Python 3.10 or higher is installed on your local machine.
2. Clone the repository and navigate to the project workspace directory.
3. Install required application packages:
   pip install -r requirements.txt
4. Initiate the local Uvicorn deployment server:
   uvicorn app.main:app --reload
5. Launch your browser window and navigate to http://127.0.0.1:8000
