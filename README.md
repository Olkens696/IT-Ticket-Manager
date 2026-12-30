# IT Ticket Manager

## Overview

IT Ticket Manager is a command-line application developed in Python as a functional prototype of a future IT help desk system.

The long-term goal of this project is to simplify the reporting and management of technical issues within organizations, allowing employees to submit tickets without having to visit the IT department whenever they encounter a problem.

The current version focuses on core ticket management functionality, local data storage, input validation, data integrity and error recovery.

It serves as a foundation for a future multi-user help desk application with centralized data storage, user authentication, access control and a graphical user interface.

## Current Features

- Create tickets with a title, description and priority.
- Display all registered tickets.
- Change ticket status (Open, In Progress, Closed).
- Search tickets by keywords in their titles or descriptions.
- Delete tickets with confirmation.
- Display ticket statistics, including priority distribution, status distribution and the percentage of closed tickets.
- Automatically generate ticket IDs and creation timestamps.
- Automatically save and load ticket data using JSON.

## Data Integrity

The application implements several mechanisms to protect stored data:

- **Atomic file replacement:** Data is written to a temporary file before replacing the original JSON file.
- **File synchronization:** Uses `flush()` and `os.fsync()` to improve data durability.
- **Directory synchronization:** Synchronizes directory metadata after replacing the data file.
- **Rollback mechanism:** Restores the previous in-memory state if a save operation fails.
- **Temporary file cleanup:** Removes temporary files after failed save operations.

## Error Handling

The application handles various errors and unexpected situations:

- Invalid or empty user input.
- Invalid menu selections.
- Nonexistent ticket IDs.
- Missing or corrupted JSON files.
- Invalid JSON structure.
- Missing required ticket fields.
- Duplicate or invalid ticket IDs.
- Invalid priorities, statuses and timestamps.
- File permission errors.
- File encoding errors.
- Failed file operations.

## Technologies

- Python 3
- JSON
- Python Standard Library:
  - `json`
  - `os`
  - `datetime`

No external dependencies are required.

## Project Structure

The application uses a modular architecture introduced in version 1.1.0.

| Module | Responsibility |
|---|---|
| `main.py` | Application entry point and main program loop |
| `menu.py` | Main menu and user navigation |
| `tickets.py` | Ticket management operations |
| `storage.py` | JSON storage and atomic file operations |
| `validators.py` | Ticket data validation |
| `ticket_statistics.py` | Ticket statistics and reporting |
| `constants.py` | Shared status and priority mappings |

This structure improves maintainability and provides a foundation for future database integration and graphical user interfaces.

## Requirements

- Python 3
- Linux or Windows
- Terminal

## Installation & Usage

Clone the repository:

```bash
git clone https://github.com/Olkens696/IT-Ticket-Manager.git
```

Navigate to the project directory:

```bash
cd IT-Ticket-Manager
```

Run the application:

```bash
python3 main.py
```

The `tickets.json` file is automatically created when the first ticket is successfully saved.

## Testing

### Version 1.0.0

The initial release successfully passed all 41 manual test cases.

| Test Category | Passed |
|---|---:|
| Functional and interface tests | 20/20 |
| JSON data validation tests | 15/15 |
| Error handling and recovery tests | 6/6 |
| **Total** | **41/41** |

### Version 1.1.0

Following the architectural refactoring, manual functional testing was performed on Linux.

- Module imports and dependencies verified.
- Ticket creation, display, modification, search and deletion tested.
- JSON storage and data validation verified.
- Statistics functionality tested.
- Windows compatibility implemented, pending verification on a Windows environment.

All manually tested functionality continues to operate correctly after the refactoring.

## Current Limitations

The current release is a standalone, single-user prototype and is not intended for production use.

- The application interface is currently available only in Polish.
- Data is stored locally in a JSON file.
- The application is designed for single-instance usage.
- Network communication and multi-user access are not yet supported.
- User authentication and access control are not yet implemented.
- The application uses a command-line interface.

## Development Roadmap

### Code Quality and Architecture

- Automated unit and integration tests.
- Modular project structure. (Done)
- Separation of business logic, data storage and user interface.
- Cross-platform compatibility.

### Backend and Multi-User Support

- Client-server architecture.
- REST API integration.
- Centralized database integration.
- Network communication between clients and the server.
- Simultaneous access for multiple users.

### Authentication and Access Control

- User accounts and secure password authentication.
- Separate employee and administrator roles.
- Role-based access control (RBAC).
- Administrator-only management features.
- Restricted access to administrative functions for regular users.

### User Interface

- Graphical user interface (GUI).
- Dedicated employee interface for submitting and tracking tickets.
- Administrative dashboard for IT support staff.
- English language support.

## Project Status

**Current version:** 1.1.0

**Development stage:** Functional prototype

This release establishes the core functionality of the project. Future development will focus on transforming the standalone command-line prototype into a fully functional multi-user IT help desk system.

## Author

Developed by **Olkens696**.

GitHub: [Olkens696](https://github.com/Olkens696)

## License

This project is licensed under the MIT License.

Originally designed and developed by Olkens696.

See the LICENSE file for details.
