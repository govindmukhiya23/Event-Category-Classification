"""
Dataset Generator for Event Category Classification
Creates synthetic dataset with event titles and descriptions
"""

import pandas as pd
import random

# Define event templates for each category
event_templates = {
    'Technical': {
        'titles': [
            'AI Workshop', 'Hackathon', 'Web Development Bootcamp', 'Machine Learning Conference',
            'Data Science Summit', 'Cloud Computing Seminar', 'Cybersecurity Training',
            'Python Programming Workshop', 'DevOps Meetup', 'Blockchain Technology Expo',
            'IoT Innovation Forum', 'Mobile App Development Contest', 'Tech Talk Series',
            'Software Engineering Symposium', 'Coding Competition', 'Technology Fair',
            'Robotics Workshop', 'Database Management Training', 'API Development Session',
            'Quantum Computing Lecture', 'Game Development Jam', 'Tech Startup Pitch',
            'Open Source Contribution Drive', 'Algorithm Design Workshop', 'Network Security Conference'
        ],
        'descriptions': [
            'Learn about {} and build practical skills through hands-on sessions',
            'Join experts discussing the latest trends in {} and innovation',
            'Comprehensive training program on {} with real-world projects',
            'Interactive workshop covering {} fundamentals and advanced concepts',
            'Explore cutting-edge technologies in {} with industry professionals',
            'Collaborative event focused on {} development and best practices',
            'Technical conference featuring {} demonstrations and networking',
            'Deep dive into {} with live coding and project implementation',
            'Professional development session on {} tools and techniques',
            'Competition and showcase of {} skills and innovations'
        ],
        'keywords': [
            'artificial intelligence', 'programming', 'software development', 'data analytics',
            'cloud services', 'security protocols', 'coding', 'technology stack',
            'digital transformation', 'innovation', 'automation', 'algorithms',
            'frameworks', 'architecture', 'scalability', 'deployment'
        ]
    },
    'Cultural': {
        'titles': [
            'Folk Dance Festival', 'Art Exhibition', 'Music Concert', 'Drama Performance',
            'Traditional Food Fair', 'Cultural Heritage Day', 'Poetry Recitation',
            'Fashion Show', 'Film Screening', 'Literature Festival', 'Craft Workshop',
            'Classical Dance Recital', 'Photography Exhibition', 'Theatre Festival',
            'Cultural Exchange Program', 'Folk Music Evening', 'Painting Competition',
            'Storytelling Session', 'Ethnic Wear Parade', 'Sculpture Display',
            'Cultural Diversity Celebration', 'Musical Evening', 'Art & Craft Fair',
            'Traditional Games Festival', 'Heritage Walk'
        ],
        'descriptions': [
            'Celebrate the richness of {} with performances and exhibitions',
            'Experience the beauty of {} through artistic expressions',
            'Join us for an evening of {} celebrating our cultural heritage',
            'Witness the magnificent display of {} and traditional arts',
            'Immerse yourself in the world of {} and cultural traditions',
            'A vibrant celebration of {} featuring local and international artists',
            'Explore the diverse aspects of {} in this cultural extravaganza',
            'Traditional event showcasing {} and community participation',
            'Cultural program highlighting {} with interactive sessions',
            'Festival celebrating {} with music, dance, and art'
        ],
        'keywords': [
            'traditional culture', 'ethnic heritage', 'folk traditions', 'artistic expression',
            'cultural diversity', 'classical arts', 'indigenous customs', 'regional festivals',
            'community celebration', 'performing arts', 'visual arts', 'cultural identity',
            'heritage preservation', 'traditional music', 'dance forms', 'handicrafts'
        ]
    },
    'Sports': {
        'titles': [
            'Football Championship', 'Basketball Tournament', 'Cricket Match',
            'Marathon Run', 'Swimming Competition', 'Tennis Open', 'Badminton League',
            'Volleyball Tournament', 'Athletics Meet', 'Table Tennis Championship',
            'Chess Competition', 'Cycling Race', 'Kabaddi Match', 'Boxing Contest',
            'Yoga Workshop', 'Fitness Boot Camp', 'Sports Day', 'Golf Tournament',
            'Wrestling Championship', 'Hockey League', 'Skating Competition',
            'Archery Contest', 'Gymnastics Event', 'Triathlon Challenge', 'E-Sports Tournament'
        ],
        'descriptions': [
            'Exciting {} event bringing together athletes from various regions',
            'Competitive {} competition with prizes and recognition for winners',
            'Join the {} challenge and test your athletic abilities',
            'Annual {} tournament featuring teams and individual participants',
            'Experience the thrill of {} in this action-packed event',
            'Professional {} contest with top players and intense matches',
            'Sports event focused on {} with coaching and skill development',
            'Championship {} competition for all age groups and skill levels',
            'Participate in the {} event promoting fitness and teamwork',
            'High-energy {} program encouraging sports and healthy lifestyle'
        ],
        'keywords': [
            'athletic performance', 'physical fitness', 'team sports', 'competition',
            'sportsmanship', 'training', 'championship', 'exercise',
            'health and wellness', 'outdoor activities', 'indoor games', 'tournaments',
            'coaching', 'player development', 'sports skills', 'endurance'
        ]
    },
    'Devotional': {
        'titles': [
            'Prayer Meeting', 'Spiritual Discourse', 'Temple Festival', 'Meditation Session',
            'Religious Ceremony', 'Bhajan Sandhya', 'Spiritual Retreat', 'Holy Scripture Reading',
            'Devotional Music Concert', 'Religious Procession', 'Spiritual Workshop',
            'Puja Ceremony', 'Kirtan Evening', 'Religious Festival', 'Spiritual Awakening Seminar',
            'Prayer Congregation', 'Sacred Ritual', 'Devotional Gathering', 'Spiritual Healing Camp',
            'Religious Discourse', 'Meditation Retreat', 'Faith-Based Workshop',
            'Holy Celebration', 'Spiritual Music Program', 'Religious Study Circle'
        ],
        'descriptions': [
            'Join the {} for spiritual enlightenment and inner peace',
            'Sacred {} bringing together devotees for worship and prayers',
            'Participate in the {} and experience divine blessings',
            'Spiritual event featuring {} with religious teachings and practices',
            'Devotional {} promoting faith, harmony, and spiritual growth',
            'Religious gathering for {} with prayer sessions and meditation',
            'Traditional {} celebrating faith and devotion with rituals',
            'Peaceful {} event focused on spirituality and self-realization',
            'Community {} fostering religious harmony and spiritual development',
            'Holy {} program with chanting, prayers, and spiritual discourse'
        ],
        'keywords': [
            'spiritual growth', 'religious faith', 'divine worship', 'meditation practice',
            'prayer sessions', 'sacred rituals', 'devotional songs', 'religious teachings',
            'inner peace', 'spiritual enlightenment', 'faith community', 'holy scriptures',
            'divine blessings', 'worship services', 'religious harmony', 'spiritual guidance'
        ]
    }
}

def generate_dataset(num_samples=250):
    """Generate synthetic event dataset"""
    data = []
    
    # Ensure balanced dataset
    samples_per_category = num_samples // 4
    
    for category, templates in event_templates.items():
        for i in range(samples_per_category):
            # Select random title and description template
            title = random.choice(templates['titles'])
            desc_template = random.choice(templates['descriptions'])
            keyword = random.choice(templates['keywords'])
            
            # Generate description
            description = desc_template.format(keyword)
            
            # Add some variation
            if random.random() > 0.5:
                extra_keyword = random.choice(templates['keywords'])
                description += f" This event also covers {extra_keyword}."
            
            data.append({
                'title': title,
                'description': description,
                'category': category
            })
    
    # Shuffle the dataset
    random.shuffle(data)
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    # Set random seed for reproducibility
    random.seed(42)
    
    # Generate dataset
    df = generate_dataset(250)
    
    # Save to CSV
    df.to_csv('event_dataset.csv', index=False)
    
    print(f"Dataset created with {len(df)} samples")
    print(f"\nCategory distribution:")
    print(df['category'].value_counts())
    print(f"\nFirst few samples:")
    print(df.head(10))
