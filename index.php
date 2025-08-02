<?php
session_start();

// Include configuration and database connection
require_once 'config/database.php';
require_once 'includes/functions.php';

// Get the current page from URL parameter
$page = isset($_GET['page']) ? $_GET['page'] : 'home';

// Security: Sanitize the page parameter
$page = preg_replace('/[^a-zA-Z0-9_-]/', '', $page);

// Define allowed pages
$allowed_pages = ['home', 'login', 'register', 'dashboard', 'logout', 'tasks'];

if (!in_array($page, $allowed_pages)) {
    $page = 'home';
}

// Handle logout
if ($page === 'logout') {
    session_destroy();
    header('Location: index.php?page=home');
    exit;
}

// Check if user is logged in for protected pages
$protected_pages = ['dashboard', 'tasks'];
if (in_array($page, $protected_pages) && !isset($_SESSION['user_id'])) {
    header('Location: index.php?page=login');
    exit;
}

?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?php echo ucfirst($page); ?> - Task Manager</title>
    <link rel="stylesheet" href="assets/css/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <a href="index.php">
                    <i class="fas fa-tasks"></i>
                    TaskMaster
                </a>
            </div>
            <div class="nav-menu">
                <?php if (isset($_SESSION['user_id'])): ?>
                    <a href="index.php?page=dashboard" class="nav-link">
                        <i class="fas fa-tachometer-alt"></i> Dashboard
                    </a>
                    <a href="index.php?page=tasks" class="nav-link">
                        <i class="fas fa-list"></i> Tasks
                    </a>
                    <a href="index.php?page=logout" class="nav-link">
                        <i class="fas fa-sign-out-alt"></i> Logout
                    </a>
                    <span class="user-welcome">Welcome, <?php echo htmlspecialchars($_SESSION['username']); ?>!</span>
                <?php else: ?>
                    <a href="index.php?page=home" class="nav-link">
                        <i class="fas fa-home"></i> Home
                    </a>
                    <a href="index.php?page=login" class="nav-link">
                        <i class="fas fa-sign-in-alt"></i> Login
                    </a>
                    <a href="index.php?page=register" class="nav-link">
                        <i class="fas fa-user-plus"></i> Register
                    </a>
                <?php endif; ?>
            </div>
        </div>
    </nav>

    <!-- Main Content -->
    <main class="main-content">
        <?php
        // Include the appropriate page
        $page_file = "pages/{$page}.php";
        if (file_exists($page_file)) {
            include $page_file;
        } else {
            include 'pages/404.php';
        }
        ?>
    </main>

    <!-- Footer -->
    <footer class="footer">
        <div class="footer-content">
            <p>&copy; 2024 TaskMaster. Made with <i class="fas fa-heart"></i> using PHP</p>
        </div>
    </footer>

    <script src="assets/js/script.js"></script>
</body>
</html>