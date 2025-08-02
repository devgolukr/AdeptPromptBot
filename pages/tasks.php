<?php
$error = '';
$success = '';

// Handle task actions
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (isset($_POST['action'])) {
        switch ($_POST['action']) {
            case 'create':
                $title = sanitize_input($_POST['title']);
                $description = sanitize_input($_POST['description']);
                $priority = sanitize_input($_POST['priority']);
                $due_date = !empty($_POST['due_date']) ? $_POST['due_date'] : null;
                
                if (empty($title)) {
                    $error = 'Task title is required.';
                } else {
                    if (create_task($_SESSION['user_id'], $title, $description, $priority, $due_date, $pdo)) {
                        $success = 'Task created successfully!';
                    } else {
                        $error = 'Failed to create task.';
                    }
                }
                break;
                
            case 'update_status':
                $task_id = (int)$_POST['task_id'];
                $status = sanitize_input($_POST['status']);
                
                if (update_task_status($task_id, $status, $pdo)) {
                    $success = 'Task status updated successfully!';
                } else {
                    $error = 'Failed to update task status.';
                }
                break;
                
            case 'delete':
                $task_id = (int)$_POST['task_id'];
                
                if (delete_task($task_id, $_SESSION['user_id'], $pdo)) {
                    $success = 'Task deleted successfully!';
                } else {
                    $error = 'Failed to delete task.';
                }
                break;
        }
    }
}

// Get filter from URL
$filter = isset($_GET['filter']) ? $_GET['filter'] : 'all';
$valid_filters = ['all', 'pending', 'in_progress', 'completed'];
if (!in_array($filter, $valid_filters)) {
    $filter = 'all';
}

// Get tasks based on filter
if ($filter === 'all') {
    $tasks = get_user_tasks($_SESSION['user_id'], $pdo);
} else {
    $tasks = get_user_tasks($_SESSION['user_id'], $pdo, $filter);
}
?>

<div class="tasks-container">
    <div class="tasks-header">
        <h1>
            <i class="fas fa-list"></i>
            My Tasks
        </h1>
        <button id="addTaskBtn" class="btn btn-primary">
            <i class="fas fa-plus"></i>
            Add New Task
        </button>
    </div>
    
    <?php if ($error): ?>
        <div class="alert alert-error">
            <i class="fas fa-exclamation-circle"></i>
            <?php echo $error; ?>
        </div>
    <?php endif; ?>
    
    <?php if ($success): ?>
        <div class="alert alert-success">
            <i class="fas fa-check-circle"></i>
            <?php echo $success; ?>
        </div>
    <?php endif; ?>
    
    <!-- Filter Tabs -->
    <div class="filter-tabs">
        <a href="index.php?page=tasks&filter=all" class="tab <?php echo $filter === 'all' ? 'active' : ''; ?>">
            <i class="fas fa-tasks"></i>
            All Tasks
        </a>
        <a href="index.php?page=tasks&filter=pending" class="tab <?php echo $filter === 'pending' ? 'active' : ''; ?>">
            <i class="fas fa-hourglass-half"></i>
            Pending
        </a>
        <a href="index.php?page=tasks&filter=in_progress" class="tab <?php echo $filter === 'in_progress' ? 'active' : ''; ?>">
            <i class="fas fa-clock"></i>
            In Progress
        </a>
        <a href="index.php?page=tasks&filter=completed" class="tab <?php echo $filter === 'completed' ? 'active' : ''; ?>">
            <i class="fas fa-check-circle"></i>
            Completed
        </a>
    </div>
    
    <!-- Add Task Modal -->
    <div id="taskModal" class="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3>
                    <i class="fas fa-plus"></i>
                    Add New Task
                </h3>
                <span class="close">&times;</span>
            </div>
            <form method="POST" class="task-form">
                <input type="hidden" name="action" value="create">
                
                <div class="form-group">
                    <label for="title">
                        <i class="fas fa-heading"></i>
                        Task Title *
                    </label>
                    <input type="text" id="title" name="title" required placeholder="Enter task title">
                </div>
                
                <div class="form-group">
                    <label for="description">
                        <i class="fas fa-align-left"></i>
                        Description
                    </label>
                    <textarea id="description" name="description" rows="4" placeholder="Enter task description (optional)"></textarea>
                </div>
                
                <div class="form-row">
                    <div class="form-group">
                        <label for="priority">
                            <i class="fas fa-exclamation"></i>
                            Priority
                        </label>
                        <select id="priority" name="priority">
                            <option value="low">Low</option>
                            <option value="medium" selected>Medium</option>
                            <option value="high">High</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="due_date">
                            <i class="fas fa-calendar"></i>
                            Due Date
                        </label>
                        <input type="date" id="due_date" name="due_date">
                    </div>
                </div>
                
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" onclick="closeModal()">Cancel</button>
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-plus"></i>
                        Create Task
                    </button>
                </div>
            </form>
        </div>
    </div>
    
    <!-- Tasks List -->
    <div class="tasks-content">
        <?php if (empty($tasks)): ?>
            <div class="empty-state">
                <i class="fas fa-inbox"></i>
                <h3>No tasks found</h3>
                <p>
                    <?php 
                    if ($filter === 'all') {
                        echo "You haven't created any tasks yet. Get started by adding your first task!";
                    } else {
                        echo "No " . str_replace('_', ' ', $filter) . " tasks found.";
                    }
                    ?>
                </p>
                <button id="emptyStateBtn" class="btn btn-primary">
                    <i class="fas fa-plus"></i>
                    Add Your First Task
                </button>
            </div>
        <?php else: ?>
            <div class="tasks-grid">
                <?php foreach ($tasks as $task): ?>
                    <div class="task-card <?php echo $task['status']; ?>" id="task-<?php echo $task['id']; ?>">
                        <div class="task-header">
                            <h4><?php echo htmlspecialchars($task['title']); ?></h4>
                            <div class="task-actions">
                                <div class="dropdown">
                                    <button class="dropdown-btn">
                                        <i class="fas fa-ellipsis-v"></i>
                                    </button>
                                    <div class="dropdown-content">
                                        <?php if ($task['status'] !== 'completed'): ?>
                                            <form method="POST" style="display: inline;">
                                                <input type="hidden" name="action" value="update_status">
                                                <input type="hidden" name="task_id" value="<?php echo $task['id']; ?>">
                                                <input type="hidden" name="status" value="completed">
                                                <button type="submit" class="dropdown-item">
                                                    <i class="fas fa-check"></i> Mark Complete
                                                </button>
                                            </form>
                                        <?php endif; ?>
                                        
                                        <?php if ($task['status'] === 'pending'): ?>
                                            <form method="POST" style="display: inline;">
                                                <input type="hidden" name="action" value="update_status">
                                                <input type="hidden" name="task_id" value="<?php echo $task['id']; ?>">
                                                <input type="hidden" name="status" value="in_progress">
                                                <button type="submit" class="dropdown-item">
                                                    <i class="fas fa-play"></i> Start Task
                                                </button>
                                            </form>
                                        <?php endif; ?>
                                        
                                        <form method="POST" style="display: inline;" onsubmit="return confirm('Are you sure you want to delete this task?')">
                                            <input type="hidden" name="action" value="delete">
                                            <input type="hidden" name="task_id" value="<?php echo $task['id']; ?>">
                                            <button type="submit" class="dropdown-item delete">
                                                <i class="fas fa-trash"></i> Delete
                                            </button>
                                        </form>
                                    </div>
                                </div>
                            </div>
                        </div>
                        
                        <?php if ($task['description']): ?>
                            <div class="task-description">
                                <p><?php echo htmlspecialchars($task['description']); ?></p>
                            </div>
                        <?php endif; ?>
                        
                        <div class="task-meta">
                            <div class="task-badges">
                                <span class="status-badge <?php echo $task['status']; ?>">
                                    <?php echo ucfirst(str_replace('_', ' ', $task['status'])); ?>
                                </span>
                                <span class="priority-badge <?php echo $task['priority']; ?>">
                                    <?php echo ucfirst($task['priority']); ?>
                                </span>
                            </div>
                            
                            <div class="task-dates">
                                <?php if ($task['due_date']): ?>
                                    <span class="due-date">
                                        <i class="fas fa-calendar"></i>
                                        Due: <?php echo format_date($task['due_date']); ?>
                                    </span>
                                <?php endif; ?>
                                <span class="created-date">
                                    <i class="fas fa-clock"></i>
                                    <?php echo time_ago($task['created_at']); ?>
                                </span>
                            </div>
                        </div>
                    </div>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>
    </div>
</div>