#!/usr/bin/env python
"""
This script creates sample data for the BlogHub application.
Run this after setting up your database and creating a superuser.
"""
import os
import django
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myapp.settings')
django.setup()

from django.contrib.auth.models import User
from bloghub.models import Category, Post, Comment, Profile

def create_sample_data():
    print("🚀 Creating sample data for BlogHub...")
    
    # Create categories
    categories_data = [
        {'name': 'Technology', 'slug': 'technology'},
        {'name': 'Travel', 'slug': 'travel'},
        {'name': 'Food & Cooking', 'slug': 'food-cooking'},
        {'name': 'Lifestyle', 'slug': 'lifestyle'},
        {'name': 'Business', 'slug': 'business'},
        {'name': 'Health & Wellness', 'slug': 'health-wellness'},
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(**cat_data)
        categories.append(category)
        if created:
            print(f"✅ Created category: {category.name}")
    
    # Create sample users (if they don't exist)
    users_data = [
        {'username': 'alice_writer', 'email': 'alice@example.com', 'first_name': 'Alice', 'last_name': 'Johnson'},
        {'username': 'bob_blogger', 'email': 'bob@example.com', 'first_name': 'Bob', 'last_name': 'Smith'},
        {'username': 'charlie_creator', 'email': 'charlie@example.com', 'first_name': 'Charlie', 'last_name': 'Brown'},
    ]
    
    users = []
    for user_data in users_data:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
            }
        )
        if created:
            user.set_password('password123')
            user.save()
            # Create profile only if it doesn't exist
            Profile.objects.get_or_create(
                user=user,
                defaults={
                    'bio': f"Passionate writer and content creator. Love sharing stories about life and experiences."
                }
            )
            print(f"✅ Created user: {user.username}")
        users.append(user)
    
    # Create sample posts
    posts_data = [
        {
            'title': 'The Future of Artificial Intelligence in Daily Life',
            'content': '''Artificial Intelligence is no longer a concept confined to science fiction movies. It's here, it's real, and it's transforming our daily lives in ways we couldn't have imagined just a decade ago.

From the moment we wake up to the time we go to sleep, AI touches various aspects of our routine. Our smartphones use AI to recognize our faces, our music streaming services use machine learning to recommend songs, and our cars are becoming increasingly autonomous.

In this post, I'll explore how AI is revolutionizing different sectors:

**Healthcare**: AI is helping doctors diagnose diseases faster and more accurately. Machine learning algorithms can analyze medical images to detect cancer cells that human eyes might miss.

**Education**: Personalized learning platforms adapt to each student's pace and learning style, making education more effective and accessible.

**Transportation**: Self-driving cars promise to reduce accidents and make transportation more efficient.

**Home Automation**: Smart homes learn our preferences and adjust lighting, temperature, and security automatically.

The key is to embrace this technology while being mindful of privacy and ethical considerations. As AI continues to evolve, we must ensure it serves humanity's best interests.

What are your thoughts on AI's role in our future? Share your experiences in the comments below!''',
            'tags': 'artificial intelligence, technology, future, innovation, machine learning',
            'category': categories[0],  # Technology
            'author': users[0],
            'status': 'published'
        },
        {
            'title': 'Hidden Gems: 10 Underrated Destinations You Must Visit',
            'content': '''Tired of crowded tourist hotspots? Looking for authentic travel experiences away from the masses? Here are 10 incredible destinations that haven't been overrun by tourism yet.

**1. Faroe Islands, Denmark**
These remote islands offer dramatic landscapes, charming villages, and some of the most sustainable tourism practices in the world.

**2. Raja Ampat, Indonesia**
A paradise for divers and marine life enthusiasts, featuring the richest marine biodiversity on Earth.

**3. Socotra Island, Yemen**
Home to plants and animals found nowhere else on Earth, this UNESCO World Heritage site feels like another planet.

**4. Svaneti, Georgia**
Medieval tower houses and pristine mountain landscapes make this region feel frozen in time.

**5. Azores, Portugal**
Volcanic lakes, hot springs, and crater lakes create a unique landscape perfect for nature lovers.

Each of these destinations offers something unique - whether it's incredible biodiversity, stunning natural beauty, or rich cultural heritage. The key to visiting these places responsibly is to respect local customs, support local businesses, and minimize your environmental impact.

Remember: the goal isn't just to take photos for social media, but to create meaningful connections and memories that will last a lifetime.

Have you visited any hidden gems recently? Share your discoveries in the comments!''',
            'tags': 'travel, hidden gems, destinations, adventure, sustainable tourism',
            'category': categories[1],  # Travel
            'author': users[1],
            'status': 'published'
        },
        {
            'title': 'From Kitchen Disaster to Culinary Success: My Cooking Journey',
            'content': '''Two years ago, I could barely boil water without burning it. Today, I'm hosting dinner parties and even considering taking professional cooking classes. This is the story of my transformation from kitchen disaster to confident home cook.

**The Wake-Up Call**
It all started when I invited friends over for dinner and served them what can only be described as "charcoal with a side of rubber" (it was supposed to be steak with pasta). The embarrassment was real, but it sparked something in me.

**Starting Small**
I began with the basics:
- Learning to properly cook eggs (harder than it sounds!)
- Mastering simple pasta dishes
- Understanding how different spices affect flavor
- Watching countless YouTube cooking tutorials

**Key Lessons Learned**
1. **Mise en place is everything** - Having all ingredients prepped before cooking makes everything smoother
2. **Taste as you go** - Your palate is your best tool
3. **Don't fear failure** - Every mistake is a learning opportunity
4. **Quality ingredients matter** - Fresh herbs and good olive oil can elevate any dish

**My Favorite Beginner-Friendly Recipes**
- Garlic butter pasta (5 ingredients, 15 minutes)
- Sheet pan roasted vegetables
- Basic tomato sauce from scratch
- Perfect scrambled eggs

The journey hasn't been without its disasters (let's not talk about the great soufflé collapse of 2023), but each failure taught me something new.

Cooking has become more than just preparing food - it's meditation, creativity, and a way to show love to the people in my life.

What's your biggest cooking disaster? Share your stories below - we've all been there!''',
            'tags': 'cooking, food, recipes, kitchen tips, beginner cooking, personal growth',
            'category': categories[2],  # Food & Cooking
            'author': users[2],
            'status': 'published'
        },
        {
            'title': 'Building Healthy Habits: Small Changes, Big Results',
            'content': '''We often think that major life changes require dramatic overhauls, but the truth is that small, consistent changes compound over time to create remarkable results. Here's how I transformed my health and well-being through micro-habits.

**The Power of 1% Better**
Instead of trying to revolutionize my entire life overnight, I focused on getting just 1% better each day. This approach, inspired by James Clear's "Atomic Habits," changed everything.

**My Transformation Journey**
Starting point: Sedentary lifestyle, poor eating habits, irregular sleep
Current state: Regular exercise routine, balanced nutrition, 7-8 hours of quality sleep

**The Micro-Habits That Made the Difference**

*Week 1-2: Foundation*
- 5-minute morning walk
- One glass of water upon waking
- 10 minutes of reading before bed

*Week 3-4: Building Momentum*
- Extended walks to 15 minutes
- Added a piece of fruit to lunch
- Started a gratitude journal (3 items daily)

*Month 2: Expanding*
- Introduced bodyweight exercises (5 push-ups, 10 squats)
- Meal prep on Sundays
- Evening phone-free hour

**Key Principles That Worked**
1. **Stack habits** - Attach new habits to existing routines
2. **Start ridiculously small** - Make it impossible to fail
3. **Focus on consistency over intensity**
4. **Celebrate small wins** - Acknowledge every victory
5. **Be patient with yourself** - Progress isn't always linear

**The Compound Effect**
After 6 months:
- Lost 25 pounds without strict dieting
- Increased energy levels throughout the day
- Better sleep quality and mood
- Stronger relationships (more present and positive)

The most surprising benefit? These changes created a ripple effect into other areas of my life - better work performance, improved relationships, and increased confidence.

**Your Turn**
What's one small change you could implement today? Remember, you don't have to climb the whole staircase - just take the first step.

Share your micro-habits or goals in the comments. Let's support each other on this journey!''',
            'tags': 'health, wellness, habits, personal development, fitness, lifestyle',
            'category': categories[5],  # Health & Wellness
            'author': users[0],
            'status': 'published'
        },
    ]
    
    posts = []
    for post_data in posts_data:
        post, created = Post.objects.get_or_create(
            title=post_data['title'],
            defaults=post_data
        )
        posts.append(post)
        if created:
            print(f"✅ Created post: {post.title}")
    
    # Create some sample comments
    comments_data = [
        {'post': posts[0], 'author': 'Tech Enthusiast', 'content': 'Great article! AI is indeed transforming our lives. I\'m particularly excited about its applications in healthcare.'},
        {'post': posts[0], 'author': 'Sarah M.', 'content': 'Thanks for sharing this perspective. Do you have any thoughts on the ethical implications of AI in daily life?'},
        {'post': posts[1], 'author': 'Wanderlust', 'content': 'The Faroe Islands have been on my bucket list for years! Your post just convinced me to finally book that trip.'},
        {'post': posts[2], 'author': 'Fellow Foodie', 'content': 'Your cooking journey is so inspiring! I\'ve been afraid to try cooking beyond instant noodles, but this gives me hope.'},
        {'post': posts[3], 'author': 'Healthy Living', 'content': 'The 1% better approach is so smart. I\'m going to try implementing one small change this week. Thank you!'},
    ]
    
    for comment_data in comments_data:
        comment, created = Comment.objects.get_or_create(**comment_data)
        if created:
            print(f"✅ Created comment by {comment.author}")
    
    print("\n🎉 Sample data creation complete!")
    print(f"📊 Summary:")
    print(f"   • Categories: {Category.objects.count()}")
    print(f"   • Users: {User.objects.count()}")
    print(f"   • Posts: {Post.objects.count()}")
    print(f"   • Comments: {Comment.objects.count()}")
    print("\n💡 You can now run 'python manage.py runserver' to see your blog!")

if __name__ == '__main__':
    create_sample_data()
