<?php
// Utility functions for the application

function sanitize_input($data) {
    $data = trim($data);
    $data = stripslashes($data);
    $data = htmlspecialchars($data);
    return $data;
}

function validate_email($email) {
    return filter_var($email, FILTER_VALIDATE_EMAIL);
}

function hash_password($password) {
    return password_hash($password, PASSWORD_DEFAULT);
}

function verify_password($password, $hash) {
    return password_verify($password, $hash);
}

function redirect($url) {
    header("Location: $url");
    exit;
}

function show_message($message, $type = 'info') {
    return "<div class='alert alert-{$type}'>
                <i class='fas fa-info-circle'></i>
                {$message}
            </div>";
}

function get_user_by_email($email, $pdo) {
    $stmt = $pdo->prepare("SELECT * FROM users WHERE email = ?");
    $stmt->execute([$email]);
    return $stmt->fetch();
}

function get_user_by_username($username, $pdo) {
    $stmt = $pdo->prepare("SELECT * FROM users WHERE username = ?");
    $stmt->execute([$username]);
    return $stmt->fetch();
}

function create_user($username, $email, $password, $pdo) {
    $hashed_password = hash_password($password);
    $stmt = $pdo->prepare("INSERT INTO users (username, email, password) VALUES (?, ?, ?)");
    return $stmt->execute([$username, $email, $hashed_password]);
}

function get_user_tasks($user_id, $pdo, $status = null) {
    if ($status) {
        $stmt = $pdo->prepare("SELECT * FROM tasks WHERE user_id = ? AND status = ? ORDER BY created_at DESC");
        $stmt->execute([$user_id, $status]);
    } else {
        $stmt = $pdo->prepare("SELECT * FROM tasks WHERE user_id = ? ORDER BY created_at DESC");
        $stmt->execute([$user_id]);
    }
    return $stmt->fetchAll();
}

function create_task($user_id, $title, $description, $priority, $due_date, $pdo) {
    $stmt = $pdo->prepare("INSERT INTO tasks (user_id, title, description, priority, due_date) VALUES (?, ?, ?, ?, ?)");
    return $stmt->execute([$user_id, $title, $description, $priority, $due_date]);
}

function update_task_status($task_id, $status, $pdo) {
    $stmt = $pdo->prepare("UPDATE tasks SET status = ? WHERE id = ?");
    return $stmt->execute([$status, $task_id]);
}

function delete_task($task_id, $user_id, $pdo) {
    $stmt = $pdo->prepare("DELETE FROM tasks WHERE id = ? AND user_id = ?");
    return $stmt->execute([$task_id, $user_id]);
}

function get_task_stats($user_id, $pdo) {
    $stmt = $pdo->prepare("SELECT 
        COUNT(*) as total,
        SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed,
        SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END) as in_progress,
        SUM(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) as pending
        FROM tasks WHERE user_id = ?");
    $stmt->execute([$user_id]);
    return $stmt->fetch();
}

function format_date($date) {
    return date('M j, Y', strtotime($date));
}

function time_ago($datetime) {
    $time = time() - strtotime($datetime);
    
    if ($time < 60) return 'just now';
    if ($time < 3600) return floor($time/60) . ' minutes ago';
    if ($time < 86400) return floor($time/3600) . ' hours ago';
    if ($time < 2592000) return floor($time/86400) . ' days ago';
    
    return date('M j, Y', strtotime($datetime));
}
?>