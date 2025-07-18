import logging
import re
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes
import json
import random

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot Token - Replace with your actual bot token
BOT_TOKEN = "7597753663:AAFrjxEKXIggwogQoy_eeszQwgVgPBmLtWk"

class PromptGenerator:
    def __init__(self):
        self.tech_stacks = {
            'web_basic': {
                'name': 'Basic Web (HTML, CSS, JS)',
                'technologies': ['HTML', 'CSS', 'JavaScript', 'PHP', 'MySQL'],
                'description': 'Traditional web development stack'
            },
            'react_full': {
                'name': 'React Full Stack',
                'technologies': ['React', 'Node.js', 'Express', 'MongoDB', 'Tailwind CSS'],
                'description': 'Modern React-based full stack'
            },
            'vue_full': {
                'name': 'Vue.js Full Stack',
                'technologies': ['Vue.js', 'Node.js', 'Express', 'PostgreSQL', 'Bootstrap'],
                'description': 'Vue.js based full stack'
            },
            'laravel_full': {
                'name': 'Laravel Full Stack',
                'technologies': ['Laravel', 'PHP', 'MySQL', 'Blade', 'Bootstrap'],
                'description': 'Laravel PHP framework'
            },
            'django_full': {
                'name': 'Django Full Stack',
                'technologies': ['Django', 'Python', 'PostgreSQL', 'HTML', 'CSS'],
                'description': 'Python Django framework'
            },
            'mobile_hybrid': {
                'name': 'Mobile Hybrid',
                'technologies': ['React Native', 'Expo', 'Firebase', 'JavaScript'],
                'description': 'Cross-platform mobile development'
            }
        }
        
        self.app_categories = {
            'ecommerce': {
                'name': 'E-commerce',
                'common_features': ['Product catalog', 'Shopping cart', 'User authentication', 'Order management', 'Payment integration', 'Admin panel'],
                'pages': ['Homepage', 'Product listing', 'Product detail', 'Cart', 'Checkout', 'User profile', 'Order history']
            },
            'social': {
                'name': 'Social Media',
                'common_features': ['User profiles', 'Posts/feeds', 'Comments', 'Likes', 'Follow system', 'Messaging'],
                'pages': ['Feed', 'Profile', 'Messages', 'Notifications', 'Settings', 'Search']
            },
            'educational': {
                'name': 'Educational Platform',
                'common_features': ['Course management', 'Video streaming', 'Quizzes', 'Progress tracking', 'Certificates'],
                'pages': ['Course catalog', 'Course detail', 'Video player', 'Quiz', 'Dashboard', 'Profile']
            },
            'business': {
                'name': 'Business Management',
                'common_features': ['Dashboard', 'Analytics', 'User management', 'Reports', 'Settings'],
                'pages': ['Dashboard', 'Reports', 'User management', 'Settings', 'Analytics']
            },
            'healthcare': {
                'name': 'Healthcare',
                'common_features': ['Appointment booking', 'Patient records', 'Doctor profiles', 'Prescription management'],
                'pages': ['Doctor listing', 'Appointment booking', 'Patient dashboard', 'Medical records']
            },
            'food_delivery': {
                'name': 'Food Delivery',
                'common_features': ['Restaurant listing', 'Menu browsing', 'Order tracking', 'Payment', 'Reviews'],
                'pages': ['Restaurant list', 'Menu', 'Cart', 'Order tracking', 'Profile']
            }
        }

    def generate_detailed_prompt(self, user_input, tech_stack, category):
        """Generate a comprehensive prompt based on user input"""
        
        # Extract app details from user input
        app_name = self.extract_app_name(user_input)
        features = self.extract_features(user_input, category)
        
        # Get technology stack
        selected_tech = self.tech_stacks.get(tech_stack, self.tech_stacks['web_basic'])
        
        # Get category details
        category_info = self.app_categories.get(category, self.app_categories['ecommerce'])
        
        # Generate comprehensive prompt
        prompt = f"""You are an expert full-stack developer. Your task is to generate a fully working mobile-first {category_info['name']} web app called **"{app_name}"**, using ONLY the following technologies:
{self.format_technologies(selected_tech['technologies'])}

NO external frameworks except the ones mentioned above should be used.
The design should resemble a real mobile application — user-friendly, responsive, and clean UI. All text selection, right-click, zoom in/out must be disabled using JavaScript.

---

## ✅ APP STRUCTURE OVERVIEW:

{self.generate_folder_structure(category)}

---

## ✅ COMMON INCLUSIONS (User & Admin Panel)

- `config.php` – one centralized DB connection (host: 127.0.0.1, user: root, pass: root)
- `header.php` – contains the top navigation, logo, search bar (if needed)
- `sidebar.php` – sliding mobile menu with navigation links
- `bottom.php` – fixed bottom navigation with icons

All UI components must use Tailwind classes only, and Font Awesome for icons.

---

## 🧑‍💻 USER PANEL – Pages Design & Functionality

{self.generate_user_pages(category_info, features)}

---

## ⚙️ ADMIN PANEL – Pages Design & Functions

{self.generate_admin_pages(category_info)}

---

## 🛠️ FEATURES TO IMPLEMENT:

{self.generate_features_list(features)}

---

## 📦 DATABASE SCHEMA (Install File Should Auto-Create)

{self.generate_database_schema(category)}

---

## 🔐 SECURITY & USER EXPERIENCE

- Disable right-click, text selection, zoom using JS
- Use `overflow-hidden`, `select-none`, and custom JS
- Validate all forms
- Use PHP sessions for login tracking
- Clean redirects on login/logout
- Consistent color scheme and typography across app

---

## 🎁 FINAL DELIVERABLE:

- Generate all required code files, folders, and placeholder assets/images as described above.
- For each file, clearly mention:
  • The filename
  • The folder/directory where it should be saved
  • The complete source code/content of the file
- All PHP files
- Assets (e.g., placeholder images)
- SQL inside `install.php`
- Folder ready to upload on localhost or hosting

{self.generate_additional_requirements(user_input)}
"""
        
        return prompt

    def extract_app_name(self, user_input):
        """Extract app name from user input"""
        # Simple regex to find app name patterns
        patterns = [
            r'app called "([^"]+)"',
            r'app named "([^"]+)"',
            r'create "([^"]+)"',
            r'build "([^"]+)"',
            r'make "([^"]+)"'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                return match.group(1)
        
        # If no specific name found, generate based on category
        return "MyApp"

    def extract_features(self, user_input, category):
        """Extract features from user input"""
        base_features = self.app_categories[category]['common_features']
        
        # Common feature keywords to look for
        feature_keywords = {
            'payment': ['payment', 'pay', 'checkout', 'billing'],
            'social': ['social', 'share', 'comment', 'like', 'follow'],
            'notification': ['notification', 'alert', 'push'],
            'search': ['search', 'filter', 'find'],
            'chat': ['chat', 'message', 'messaging'],
            'location': ['location', 'map', 'gps'],
            'rating': ['rating', 'review', 'feedback'],
            'analytics': ['analytics', 'report', 'dashboard'],
            'multilingual': ['multilingual', 'language', 'translate'],
            'api': ['api', 'integration', 'third-party']
        }
        
        additional_features = []
        user_input_lower = user_input.lower()
        
        for feature, keywords in feature_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                additional_features.append(feature)
        
        return base_features + additional_features

    def format_technologies(self, technologies):
        """Format technologies list with checkmarks"""
        return '\n'.join([f"✅ {tech}" for tech in technologies])

    def generate_folder_structure(self, category):
        """Generate folder structure based on category"""
        base_structure = """📁 Root Folder
┣ 📁 includes
┃ ┣ header.php
┃ ┣ sidebar.php
┃ ┣ bottom.php
┃ ┗ config.php
┣ 📁 admin
┃ ┣ login.php
┃ ┣ index.php
┃ ┣ users.php
┃ ┣ settings.php
┃ ┗ 📁 common
┃   ┣ header.php
┃   ┣ sidebar.php
┃   ┗ bottom.php
┣ login.php
┣ index.php
┣ profile.php
┣ install.php
┗ .htaccess"""
        
        category_specific = {
            'ecommerce': """┣ product.php
┣ product_detail.php
┣ cart.php
┣ checkout.php
┣ payment.php
┣ order.php""",
            'social': """┣ feed.php
┣ post.php
┣ messages.php
┣ notifications.php""",
            'educational': """┣ courses.php
┣ course_detail.php
┣ video.php
┣ quiz.php
┣ dashboard.php""",
            'business': """┣ dashboard.php
┣ reports.php
┣ analytics.php
┣ management.php""",
            'healthcare': """┣ doctors.php
┣ appointment.php
┣ records.php
┣ prescription.php""",
            'food_delivery': """┣ restaurants.php
┣ menu.php
┣ cart.php
┣ order_tracking.php"""
        }
        
        return base_structure.replace('┣ profile.php', 
                                    category_specific.get(category, '') + '\n┣ profile.php')

    def generate_user_pages(self, category_info, features):
        """Generate user pages description"""
        pages_description = """### 1. login.php
- Design: Two tabs – Login and Sign Up in same file.
- Fields: Email, Password | Name, Phone, Email, Password (for signup)
- Use AJAX to verify user, show error/loading properly
- On success, redirect to `index.php`

### 2. index.php (Homepage)
- Modern mobile-first design with clean UI
- Navigation and search functionality
- Featured content grid layout
- Quick action buttons"""
        
        # Add category-specific pages
        if 'Product catalog' in features:
            pages_description += """

### 3. product.php
- Grid layout showing products by category
- Filters on top (Price, Sort by New/Price)
- Each product clickable to go to product detail

### 4. product_detail.php
- Image slider (basic JS based)
- Product name, price, description, stock status
- "Add to cart" button with quantity selector
- Related products below"""
        
        if 'Shopping cart' in features:
            pages_description += """

### 5. cart.php
- Cart items list with image, name, price, quantity
- Total price at bottom
- Update/Delete via AJAX
- Proceed to Checkout button"""
        
        return pages_description

    def generate_admin_pages(self, category_info):
        """Generate admin pages description"""
        return """### 1. login.php
- Simple login page for admin
- Fields: Username & Password

### 2. index.php
- Mobile-app style Admin Dashboard with clean, modern UI
- Show quick stats using small Tailwind grid cards
- Cards with icons, labels & numbers in vibrant design
- Compact, responsive layout for mobile and large screens
- Include quick-action buttons

### 3. users.php
- List all registered users
- Add/Edit/Delete users functionality
- User role management

### 4. settings.php
- Update admin info/password
- App configuration settings
- System preferences"""

    def generate_features_list(self, features):
        """Generate features list"""
        base_features = """- AJAX-based **CRUD operations** everywhere
- Simple square loading modal on actions (with animated dotted loader)
- Reusable modals using Tailwind classes
- Keep code inside the same file — no API route separation
- `install.php` must:
  - Create database and all required tables
  - Insert default admin credentials
  - Create folders if needed (e.g., images)
  - Redirect to login after install"""
        
        additional_features = []
        if 'payment' in features:
            additional_features.append("- Secure payment gateway integration")
        if 'notification' in features:
            additional_features.append("- Real-time notification system")
        if 'search' in features:
            additional_features.append("- Advanced search and filter functionality")
        if 'chat' in features:
            additional_features.append("- Real-time messaging system")
        
        return base_features + '\n' + '\n'.join(additional_features)

    def generate_database_schema(self, category):
        """Generate database schema based on category"""
        base_schema = """- users (id, name, phone, email, password, created_at)
- admin (id, username, password)
- settings (id, key, value)"""
        
        category_schemas = {
            'ecommerce': """- categories (id, name, image)
- products (id, cat_id, name, description, price, stock, image, created_at)
- orders (id, user_id, total_amount, status, created_at)
- order_items (id, order_id, product_id, quantity, price)
- cart (id, user_id, product_id, quantity)""",
            'social': """- posts (id, user_id, content, image, created_at)
- comments (id, post_id, user_id, content, created_at)
- likes (id, post_id, user_id, created_at)
- followers (id, user_id, follower_id, created_at)
- messages (id, sender_id, receiver_id, message, created_at)""",
            'educational': """- courses (id, title, description, price, instructor_id, created_at)
- lessons (id, course_id, title, video_url, content, order_num)
- enrollments (id, user_id, course_id, created_at)
- progress (id, user_id, lesson_id, completed, created_at)
- quizzes (id, course_id, title, questions)""",
            'business': """- projects (id, name, description, status, created_at)
- tasks (id, project_id, user_id, title, description, status)
- reports (id, user_id, title, content, created_at)
- analytics (id, metric_name, value, date)""",
            'healthcare': """- doctors (id, name, specialization, phone, email, experience)
- appointments (id, user_id, doctor_id, date, time, status)
- medical_records (id, user_id, doctor_id, diagnosis, prescription)
- prescriptions (id, record_id, medicines, dosage)""",
            'food_delivery': """- restaurants (id, name, address, phone, rating, image)
- menu_items (id, restaurant_id, name, description, price, image)
- orders (id, user_id, restaurant_id, total_amount, status, created_at)
- order_items (id, order_id, menu_item_id, quantity, price)
- delivery_tracking (id, order_id, status, location, updated_at)"""
        }
        
        return base_schema + '\n' + category_schemas.get(category, '')

    def generate_additional_requirements(self, user_input):
        """Generate additional requirements based on user input"""
        requirements = []
        
        if 'indian' in user_input.lower() or 'rupee' in user_input.lower():
            requirements.append("- All pricing/revenue values should be displayed in Indian Rupees (₹) format")
        
        if 'multilingual' in user_input.lower():
            requirements.append("- Implement multi-language support (English, Hindi)")
        
        if 'responsive' in user_input.lower():
            requirements.append("- Ensure full responsive design for all screen sizes")
        
        if 'seo' in user_input.lower():
            requirements.append("- Implement basic SEO optimization")
        
        return '\n'.join(requirements) if requirements else "- Ensure clean, production-ready code"

# Initialize the prompt generator
prompt_gen = PromptGenerator()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Start command handler"""
    welcome_message = """🚀 **Prompt Generator Bot by Adept Code** 🚀

मैं आपके लिए detailed full-stack App development prompts generate करता हूँ!

**कैसे use करें:**
1. /create command use करें
2. अपना app idea बताएं
3. Technology stack choose करें
4. Category select करें
5. Ready-to-use detailed prompt पाएं!

**Commands:**
/create - नया prompt generate करें
/help - Help और examples देखें
/examples - Sample ideas देखें

चलिए शुरू करते हैं! /create command use करें 👇"""
    
    await update.message.reply_text(welcome_message, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Help command handler"""
    help_text = """📚 **Help & Examples**

**Available Tech Stacks:**
• Basic Web (HTML, CSS, JS, PHP, MySQL)
• React Full Stack (React, Node.js, Express, MongoDB)
• Vue.js Full Stack (Vue.js, Node.js, Express, PostgreSQL)
• Laravel Full Stack (Laravel, PHP, MySQL)
• Django Full Stack (Django, Python, PostgreSQL)
• Mobile Hybrid (React Native, Expo, Firebase)

**App Categories:**
• E-commerce (Shopping apps)
• Social Media (Social networking)
• Educational (Learning platforms)
• Business Management (CRM, ERP)
• Healthcare (Medical apps)
• Food Delivery (Restaurant apps)

**Example Ideas:**
• "Create an e-commerce app called ShopMart with product catalog and payment"
• "Build a social media app like Instagram with posts and comments"
• "Make an educational platform for online courses with video streaming"
• "Create a food delivery app with restaurant listings and order tracking"

बस /create command use करें और अपना idea share करें!"""
    
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def examples_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Examples command handler"""
    examples = """💡 **Sample App Ideas**

**E-commerce Examples:**
• "Create an online clothing store with payment gateway"
• "Build a multi-vendor marketplace like Amazon"
• "Make a grocery delivery app with cart and checkout"

**Social Media Examples:**
• "Create a Instagram clone with photo sharing"
• "Build a Twitter-like app with posts and comments"
• "Make a LinkedIn clone for professionals"

**Educational Examples:**
• "Create an online course platform with video lectures"
• "Build a quiz application with progress tracking"
• "Make a coding bootcamp website with assignments"

**Business Examples:**
• "Create a CRM system for sales management"
• "Build an inventory management system"
• "Make a project management tool like Trello"

**Healthcare Examples:**
• "Create a doctor appointment booking system"
• "Build a patient management system"
• "Make a telemedicine platform with video calls"

**Food Delivery Examples:**
• "Create a restaurant ordering app like Zomato"
• "Build a food delivery platform with tracking"
• "Make a recipe sharing app with ratings"

अब /create command use करके अपना unique idea share करें!"""
    
    await update.message.reply_text(examples, parse_mode='Markdown')

async def create_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Create prompt command handler"""
    message = """🎯 **Prompt Generator Started!**

कृपया अपना app idea detail में बताएं:

**Example format:**
"Create an e-commerce app called 'ShopMart' with product catalog, shopping cart, payment gateway, user authentication, and admin panel for managing products and orders."

**Tips:**
• App का name mention करें
• Main features बताएं
• Special requirements add करें
• Target audience के बारे में बताएं

अपना idea type करें 👇"""
    
    context.user_data['state'] = 'waiting_for_idea'
    await update.message.reply_text(message, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle user messages based on current state"""
    user_state = context.user_data.get('state', 'idle')
    
    if user_state == 'waiting_for_idea':
        # Store user idea and show tech stack options
        context.user_data['user_idea'] = update.message.text
        await show_tech_stack_options(update, context)
    
    elif user_state == 'idle':
        # Default response for general messages
        await update.message.reply_text(
            "कृपया /create command use करके prompt generation शुरू करें, या /help command से help लें।"
        )

async def show_tech_stack_options(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show technology stack options"""
    keyboard = []
    
    for key, tech in prompt_gen.tech_stacks.items():
        keyboard.append([InlineKeyboardButton(
            f"🔧 {tech['name']}", 
            callback_data=f"tech_{key}"
        )])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "👨‍💻 **Technology Stack Select करें:**\n\nकौन सा tech stack use करना चाहते हैं?",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
    
    context.user_data['state'] = 'waiting_for_tech'

async def show_category_options(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show app category options"""
    keyboard = []
    
    for key, category in prompt_gen.app_categories.items():
        keyboard.append([InlineKeyboardButton(
            f"📱 {category['name']}", 
            callback_data=f"cat_{key}"
        )])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.effective_message.edit_text(
        "🎯 **App Category Select करें:**\n\nआपका app किस category में आता है?",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
    
    context.user_data['state'] = 'waiting_for_category'

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button callbacks"""
    query = update.callback_query
    await query.answer()
    
    if query.data.startswith('tech_'):
        # Technology stack selected
        tech_stack = query.data.replace('tech_', '')
        context.user_data['tech_stack'] = tech_stack
        
        selected_tech = prompt_gen.tech_stacks[tech_stack]
        await query.edit_message_text(
            f"✅ **Selected Tech Stack:** {selected_tech['name']}\n\n"
            f"**Technologies:** {', '.join(selected_tech['technologies'])}"
        )
        
        # Show category options after a brief pause
        await show_category_options(update, context)
    
    elif query.data.startswith('cat_'):
        # Category selected
        category = query.data.replace('cat_', '')
        context.user_data['category'] = category
        
        selected_category = prompt_gen.app_categories[category]
        await query.edit_message_text(
            f"✅ **Selected Category:** {selected_category['name']}\n\n"
            f"**Common Features:** {', '.join(selected_category['common_features'][:3])}..."
        )
        
        # Generate the prompt
        await generate_final_prompt(update, context)

async def generate_final_prompt(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Generate and send the final detailed prompt"""
    # Show loading message
    loading_message = await update.effective_chat.send_message("🔄 **Generating detailed prompt...**\n\nकृपया wait करें, आपका detailed prompt ready हो रहा है...", parse_mode='Markdown')
    
    try:
        # Get stored data
        user_idea = context.user_data.get('user_idea', '')
        tech_stack = context.user_data.get('tech_stack', 'web_basic')
        category = context.user_data.get('category', 'ecommerce')
        
        # Generate the detailed prompt
        detailed_prompt = prompt_gen.generate_detailed_prompt(user_idea, tech_stack, category)
        
        # Split the prompt into chunks if it's too long
        max_length = 4096
        if len(detailed_prompt) > max_length:
            chunks = [detailed_prompt[i:i+max_length] for i in range(0, len(detailed_prompt), max_length)]
            
            await loading_message.edit_text("✅ **Prompt Generated Successfully!**\n\n📝 **Part 1:**")
            
            for i, chunk in enumerate(chunks):
                if i == 0:
                    await update.effective_chat.send_message(f"```\n{chunk}\n```", parse_mode='Markdown')
                else:
                    await update.effective_chat.send_message(f"📝 **Part {i+1}:**\n\n```\n{chunk}\n```", parse_mode='Markdown')
        else:
            await loading_message.edit_text("✅ **Prompt Generated Successfully!**")
            await update.effective_chat.send_message(f"```\n{detailed_prompt}\n```", parse_mode='Markdown')
        
        # Send completion message
        completion_message = """🎉 **Prompt Ready!**

आपका detailed prompt तैयार है! इसे copy करके किसी भी AI tool (ChatGPT, Claude, etc.) में paste करें।

**Next Steps:**
1. Prompt को copy करें
2. AI tool में paste करें
3. Complete code generate करें
4. अपना app ready करें!

नया prompt generate करने के लिए /create command use करें।

**Happy Coding!** 🚀"""
        
        await update.effective_chat.send_message(completion_message, parse_mode='Markdown')
        
    except Exception as e:
        logger.error(f"Error generating prompt: {e}")
        await loading_message.edit_text("❌ **Error:** Prompt generate करने में error आया। कृपया फिर से try करें।")
    
    finally:
        # Reset user state
        context.user_data.clear()

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle errors"""
    logger.error(f"Update {update} caused error {context.error}")
    
    if update.effective_message:
        await update.effective_message.reply_text(
            "⚠️ **Error occurred!**\n\nकुछ गलत हुआ है। कृपया /start command से फिर से शुरू करें।"
        )

def main() -> None:
    """Main function to run the bot"""
    # Create the Application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("examples", examples_command))
    application.add_handler(CommandHandler("create", create_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Add error handler
    application.add_error_handler(error_handler)
    
    # Start the bot
    print("🤖 Bot starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()