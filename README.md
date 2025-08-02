# TaskMaster - PHP Task Management Web Application

![TaskMaster](https://img.shields.io/badge/PHP-TaskMaster-blue)
![Version](https://img.shields.io/badge/version-1.0.0-green)
![License](https://img.shields.io/badge/license-MIT-blue)

TaskMaster is a modern, responsive PHP-based task management web application that helps users organize their daily tasks, track progress, and boost productivity.

## 🚀 Features

- **User Authentication**: Secure registration and login system
- **Task Management**: Create, update, delete, and organize tasks
- **Task Filtering**: Filter tasks by status (pending, in progress, completed)
- **Priority Levels**: Set task priorities (low, medium, high)
- **Due Dates**: Set and track task deadlines
- **Progress Tracking**: Visual progress indicators and statistics
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Modern UI**: Beautiful, intuitive interface with smooth animations
- **Security**: Password hashing, SQL injection prevention, XSS protection

## 🛠️ Technology Stack

- **Backend**: PHP 7.4+
- **Database**: MySQL 5.7+
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Icons**: Font Awesome 6.0
- **Architecture**: MVC-like structure with separation of concerns

## 📋 Requirements

- PHP 7.4 or higher
- MySQL 5.7 or higher
- Web server (Apache/Nginx)
- PDO MySQL extension enabled

## 🔧 Installation

### 1. Clone or Download

```bash
git clone https://github.com/yourusername/taskmaster.git
cd taskmaster
```

### 2. Database Setup

1. Create a new MySQL database:
```sql
CREATE DATABASE taskmaster_db;
```

2. Update database configuration in `config/database.php`:
```php
define('DB_HOST', 'localhost');
define('DB_NAME', 'taskmaster_db');
define('DB_USER', 'your_username');
define('DB_PASS', 'your_password');
```

3. The application will automatically create the required tables on first run.

### 3. Web Server Configuration

#### Apache
Make sure your document root points to the application directory and that `.htaccess` files are enabled.

#### Nginx
Configure your server block to point to the application directory.

### 4. File Permissions

Ensure your web server has read access to all files:
```bash
chmod -R 644 *
chmod -R 755 */
```

## 🎯 Usage

### Getting Started

1. Navigate to your application URL in a web browser
2. Click "Register" to create a new account
3. Fill in your details and create your account
4. Login with your credentials
5. Start creating and managing your tasks!

### Creating Tasks

1. Go to the "Tasks" page or Dashboard
2. Click "Add New Task"
3. Fill in the task details:
   - **Title**: Required task name
   - **Description**: Optional detailed description
   - **Priority**: Low, Medium, or High
   - **Due Date**: Optional deadline
4. Click "Create Task"

### Managing Tasks

- **Update Status**: Use the dropdown menu on each task to mark as "In Progress" or "Completed"
- **Filter Tasks**: Use the filter tabs to view tasks by status
- **Delete Tasks**: Use the dropdown menu to delete unwanted tasks

### Dashboard Features

- **Statistics**: View your task completion statistics
- **Progress Bar**: Visual representation of your progress
- **Recent Tasks**: Quick view of your latest tasks
- **Quick Actions**: Fast access to common actions

## 📁 Project Structure

```
taskmaster/
├── index.php                 # Main entry point and routing
├── config/
│   └── database.php          # Database configuration and setup
├── includes/
│   └── functions.php         # Utility functions
├── pages/
│   ├── home.php             # Landing page
│   ├── login.php            # Login page
│   ├── register.php         # Registration page
│   ├── dashboard.php        # User dashboard
│   ├── tasks.php            # Task management page
│   └── 404.php              # Error page
├── assets/
│   ├── css/
│   │   └── style.css        # Main stylesheet
│   └── js/
│       └── script.js        # JavaScript functionality
└── README.md                # Project documentation
```

## 🔒 Security Features

- **Password Hashing**: Using PHP's `password_hash()` function
- **SQL Injection Prevention**: Prepared statements with PDO
- **XSS Protection**: Input sanitization and output escaping
- **Session Management**: Secure session handling
- **CSRF Protection**: Form validation and user verification
- **Input Validation**: Server-side validation for all forms

## 🎨 Customization

### Changing Colors

Edit the CSS variables in `assets/css/style.css`:
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
    --success-color: #28a745;
    --warning-color: #ffc107;
    --danger-color: #dc3545;
}
```

### Adding New Features

1. Create new page files in the `pages/` directory
2. Add corresponding routes in `index.php`
3. Add database functions in `includes/functions.php`
4. Style your new pages in `assets/css/style.css`

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Errors**
   - Check your database credentials in `config/database.php`
   - Ensure MySQL service is running
   - Verify database exists

2. **Permission Errors**
   - Check file permissions
   - Ensure web server has read access

3. **Blank Pages**
   - Enable PHP error reporting
   - Check PHP error logs
   - Verify PHP version compatibility

### Debug Mode

To enable error reporting, add this to the top of `index.php`:
```php
error_reporting(E_ALL);
ini_set('display_errors', 1);
```

## 🚀 Deployment

### Production Checklist

- [ ] Update database credentials
- [ ] Disable error reporting
- [ ] Enable HTTPS
- [ ] Set proper file permissions
- [ ] Configure backup strategy
- [ ] Test all functionality

### Environment Configuration

For production, consider:
- Using environment variables for sensitive data
- Implementing proper logging
- Setting up database backups
- Configuring caching
- Enabling compression

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Font Awesome for the beautiful icons
- PHP community for excellent documentation
- Modern CSS techniques for responsive design
- Open source community for inspiration

## 📞 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section
2. Search existing issues
3. Create a new issue with detailed information
4. Contact the development team

## 🔄 Version History

- **v1.0.0** - Initial release
  - User authentication system
  - Complete task management
  - Responsive design
  - Modern UI/UX

---

**Built with ❤️ using PHP**