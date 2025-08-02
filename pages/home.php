<div class="hero-section">
    <div class="hero-content">
        <h1>Welcome to TaskMaster</h1>
        <p class="hero-subtitle">Organize your life, boost your productivity</p>
        <p class="hero-description">
            TaskMaster is a powerful, easy-to-use task management application that helps you stay organized 
            and productive. Create tasks, set priorities, track progress, and achieve your goals.
        </p>
        <div class="hero-buttons">
            <?php if (!isset($_SESSION['user_id'])): ?>
                <a href="index.php?page=register" class="btn btn-primary">
                    <i class="fas fa-rocket"></i> Get Started
                </a>
                <a href="index.php?page=login" class="btn btn-secondary">
                    <i class="fas fa-sign-in-alt"></i> Sign In
                </a>
            <?php else: ?>
                <a href="index.php?page=dashboard" class="btn btn-primary">
                    <i class="fas fa-tachometer-alt"></i> Go to Dashboard
                </a>
                <a href="index.php?page=tasks" class="btn btn-secondary">
                    <i class="fas fa-list"></i> View Tasks
                </a>
            <?php endif; ?>
        </div>
    </div>
</div>

<div class="features-section">
    <div class="container">
        <h2>Why Choose TaskMaster?</h2>
        <div class="features-grid">
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-tasks"></i>
                </div>
                <h3>Task Management</h3>
                <p>Create, organize, and track your tasks with ease. Set priorities and due dates to stay on top of everything.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-chart-line"></i>
                </div>
                <h3>Progress Tracking</h3>
                <p>Monitor your productivity with detailed statistics and visual progress indicators.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-mobile-alt"></i>
                </div>
                <h3>Responsive Design</h3>
                <p>Access your tasks from any device. Our responsive design works perfectly on desktop, tablet, and mobile.</p>
            </div>
            
            <div class="feature-card">
                <div class="feature-icon">
                    <i class="fas fa-shield-alt"></i>
                </div>
                <h3>Secure & Private</h3>
                <p>Your data is protected with industry-standard security measures and encryption.</p>
            </div>
        </div>
    </div>
</div>

<div class="cta-section">
    <div class="container">
        <h2>Ready to Get Organized?</h2>
        <p>Join thousands of users who have transformed their productivity with TaskMaster.</p>
        <?php if (!isset($_SESSION['user_id'])): ?>
            <a href="index.php?page=register" class="btn btn-primary btn-large">
                <i class="fas fa-user-plus"></i> Create Free Account
            </a>
        <?php endif; ?>
    </div>
</div>