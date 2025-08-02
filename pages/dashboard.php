<?php
// Get user statistics
$stats = get_task_stats($_SESSION['user_id'], $pdo);
$recent_tasks = get_user_tasks($_SESSION['user_id'], $pdo);
$recent_tasks = array_slice($recent_tasks, 0, 5); // Show only 5 recent tasks
?>

<div class="dashboard-container">
    <div class="dashboard-header">
        <h1>
            <i class="fas fa-tachometer-alt"></i>
            Dashboard
        </h1>
        <p>Welcome back, <?php echo htmlspecialchars($_SESSION['username']); ?>! Here's your productivity overview.</p>
    </div>
    
    <div class="stats-grid">
        <div class="stat-card total">
            <div class="stat-icon">
                <i class="fas fa-tasks"></i>
            </div>
            <div class="stat-content">
                <h3><?php echo $stats['total'] ?? 0; ?></h3>
                <p>Total Tasks</p>
            </div>
        </div>
        
        <div class="stat-card completed">
            <div class="stat-icon">
                <i class="fas fa-check-circle"></i>
            </div>
            <div class="stat-content">
                <h3><?php echo $stats['completed'] ?? 0; ?></h3>
                <p>Completed</p>
            </div>
        </div>
        
        <div class="stat-card in-progress">
            <div class="stat-icon">
                <i class="fas fa-clock"></i>
            </div>
            <div class="stat-content">
                <h3><?php echo $stats['in_progress'] ?? 0; ?></h3>
                <p>In Progress</p>
            </div>
        </div>
        
        <div class="stat-card pending">
            <div class="stat-icon">
                <i class="fas fa-hourglass-half"></i>
            </div>
            <div class="stat-content">
                <h3><?php echo $stats['pending'] ?? 0; ?></h3>
                <p>Pending</p>
            </div>
        </div>
    </div>
    
    <?php if ($stats['total'] > 0): ?>
        <div class="progress-section">
            <h2>
                <i class="fas fa-chart-pie"></i>
                Progress Overview
            </h2>
            <div class="progress-bar-container">
                <?php 
                $completion_rate = $stats['total'] > 0 ? ($stats['completed'] / $stats['total']) * 100 : 0;
                ?>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: <?php echo $completion_rate; ?>%"></div>
                </div>
                <span class="progress-text"><?php echo round($completion_rate, 1); ?>% Complete</span>
            </div>
        </div>
    <?php endif; ?>
    
    <div class="recent-tasks-section">
        <div class="section-header">
            <h2>
                <i class="fas fa-history"></i>
                Recent Tasks
            </h2>
            <a href="index.php?page=tasks" class="btn btn-primary">
                <i class="fas fa-plus"></i>
                Add New Task
            </a>
        </div>
        
        <?php if (empty($recent_tasks)): ?>
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <h3>No tasks yet</h3>
                <p>Get started by creating your first task!</p>
                <a href="index.php?page=tasks" class="btn btn-primary">
                    <i class="fas fa-plus"></i>
                    Create Task
                </a>
            </div>
        <?php else: ?>
            <div class="tasks-list">
                <?php foreach ($recent_tasks as $task): ?>
                    <div class="task-item <?php echo $task['status']; ?>">
                        <div class="task-content">
                            <h4><?php echo htmlspecialchars($task['title']); ?></h4>
                            <?php if ($task['description']): ?>
                                <p><?php echo htmlspecialchars(substr($task['description'], 0, 100)) . (strlen($task['description']) > 100 ? '...' : ''); ?></p>
                            <?php endif; ?>
                            <div class="task-meta">
                                <span class="status-badge <?php echo $task['status']; ?>">
                                    <?php echo ucfirst(str_replace('_', ' ', $task['status'])); ?>
                                </span>
                                <span class="priority-badge <?php echo $task['priority']; ?>">
                                    <?php echo ucfirst($task['priority']); ?>
                                </span>
                                <span class="task-date">
                                    <i class="fas fa-clock"></i>
                                    <?php echo time_ago($task['created_at']); ?>
                                </span>
                            </div>
                        </div>
                        <div class="task-actions">
                            <a href="index.php?page=tasks#task-<?php echo $task['id']; ?>" class="btn btn-small">
                                <i class="fas fa-eye"></i>
                            </a>
                        </div>
                    </div>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>
    </div>
    
    <div class="quick-actions">
        <h2>
            <i class="fas fa-bolt"></i>
            Quick Actions
        </h2>
        <div class="actions-grid">
            <a href="index.php?page=tasks" class="action-card">
                <i class="fas fa-plus"></i>
                <span>Add Task</span>
            </a>
            <a href="index.php?page=tasks&filter=pending" class="action-card">
                <i class="fas fa-list"></i>
                <span>View Pending</span>
            </a>
            <a href="index.php?page=tasks&filter=completed" class="action-card">
                <i class="fas fa-check"></i>
                <span>Completed Tasks</span>
            </a>
        </div>
    </div>
</div>