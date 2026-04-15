import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
django.setup()

from store.models import Category, Book

def run():
    print("Clearing old books...")
    Book.objects.all().delete()
    
    # Create Categories
    fiction, _ = Category.objects.get_or_create(name='Fiction', slug='fiction')
    sci_fi, _ = Category.objects.get_or_create(name='Science Fiction', slug='science-fiction')
    fantasy, _ = Category.objects.get_or_create(name='Fantasy', slug='fantasy')
    business, _ = Category.objects.get_or_create(name='Business & Tech', slug='business-tech')
    mystery, _ = Category.objects.get_or_create(name='Mystery & Thriller', slug='mystery-thriller')
    self_help, _ = Category.objects.get_or_create(name='Self-Help', slug='self-help')
    
    categories = [fiction, sci_fi, fantasy, business, mystery, self_help]
    
    # Vocabulary for generation
    adjectives = ["Silent", "Hidden", "Final", "Forgotten", "Broken", "Lost", "Golden", "Midnight", "Quantum", "Minimalist", "Dark", "Radiant", "Boundless", "Echoing", "Invisible"]
    nouns = ["Echoes", "Horizons", "Embers", "Startups", "Witness", "Paradox", "Manager", "Shadow", "Crown", "Algorithm", "Mind", "Journey", "Dream", "Code", "Universe"]
    first_names = ["John", "Sarah", "David", "Elara", "Michael", "Emma", "Robert", "Olivia", "James", "Sophia", "William", "Isabella", "Alexander", "Mia", "Daniel"]
    last_names = ["Vance", "Sterling", "Moon", "Coder", "Jenks", "Black", "Rostova", "Chen", "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller"]
    
    # Image templates
    images = [
        "https://images.unsplash.com/photo-1544947950-fa07a98d237f?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1620121692029-d088224ddc74?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1512820790803-83ca734da794?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1589829085413-56de8ae18c73?q=80&w=600&auto=format&fit=crop",
        "https://plus.unsplash.com/premium_photo-1677187301438-fb1c7505191c?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1587876931567-564ce588bfbd?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1532012197267-da84d127e765?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1491841550275-ad7854e35ca6?q=80&w=600&auto=format&fit=crop",
        "https://images.unsplash.com/photo-1507721999472-8ed4421c4af2?q=80&w=600&auto=format&fit=crop"
    ]
    
    summaries = [
        "A compelling narrative that dives into profound psychological themes. The AI analysis highly commends the emotional depth and resonant storytelling.",
        "An intense, action-packed thrill ride. AI sentiment tracking registers constant excitement and well-structured pacing throughout.",
        "A highly informative, data-centric volume. The algorithms highlight practical takeaways and extremely robust real-world value.",
        "A slow-burn story focusing on themes of isolation and understanding. AI models indicate a soothing prose style that resonates for hours after reading.",
        "Extremely intricate and theoretically dense. Praised by the AI system for maintaining scientific/factual accuracy while creating an engaging structure.",
        "Considered a foundational text by modern AI metrics. The book balances accessibility with deep theoretical concepts.",
        "Highly recommended by our AI for fans of immersive world-building and character-driven plot arcs."
    ]

    print("Generating 100 books...")
    created_books = []
    
    for i in range(100):
        c = random.choice(categories)
        title = f"The {random.choice(adjectives)} {random.choice(nouns)}"
        if random.random() > 0.7:
            title = f"{random.choice(adjectives)} {random.choice(nouns)}"
            
        author = f"{random.choice(first_names)} {random.choice(last_names)}"
        
        # Reasonable Indian Rupee pricing (e.g. 199 to 899)
        base_prices = [199.00, 249.00, 299.00, 349.00, 399.00, 449.00, 499.00, 549.00, 599.00, 699.00, 799.00, 899.00]
        price = random.choice(base_prices)
        
        desc = f"An incredible journey through the world of {c.name.lower()}. {title} explores the boundaries of what is possible, pushing the reader to think deeply about reality."
        
        b = Book(
            category=c,
            title=title,
            author=author,
            price=price,
            description=desc,
            ai_summary=random.choice(summaries),
            stock=random.randint(5, 100),
            cover_image_url=random.choice(images)
        )
        created_books.append(b)
        
    Book.objects.bulk_create(created_books)
        
    print(f"Database successfully updated. Inserted {len(created_books)} books total!")

if __name__ == '__main__':
    run()
