from django.core.management.base import BaseCommand
from django.utils.text import slugify
from django.utils import timezone
from datetime import timedelta
from news.models import Article
import random

class Command(BaseCommand):
    help = 'Populate the database with sample news articles'
    
    def handle(self, *args, **options):
        # Clear existing articles
        Article.objects.all().delete()
        
        sample_articles = [
            {
                'title': 'Revolutionary AI Technology Transforms Healthcare Industry',
                'summary': 'New artificial intelligence breakthrough enables early disease detection with 95% accuracy, promising to revolutionize medical diagnostics.',
                'content': '''Medical researchers have unveiled a groundbreaking AI system that can detect early signs of various diseases with unprecedented accuracy. The technology uses advanced machine learning algorithms to analyze medical images and patient data, identifying potential health issues weeks or even months before traditional methods.

The system has been tested on over 100,000 patients across multiple hospitals, showing remarkable results in detecting cancer, heart disease, and neurological conditions. "This technology represents a paradigm shift in how we approach preventive medicine," said Dr. Sarah Johnson, lead researcher on the project.

The AI system works by analyzing patterns in medical data that are invisible to the human eye. It processes X-rays, MRI scans, blood tests, and other diagnostic information to create a comprehensive health profile for each patient. The technology has already been implemented in several major medical centers and is expected to be widely available within the next two years.

Healthcare providers are optimistic about the potential impact of this technology. Early detection means better treatment outcomes and reduced healthcare costs. Patients who receive early intervention have significantly higher recovery rates and require less intensive treatments.

The development team is now working on expanding the system's capabilities to include rare diseases and genetic conditions. They are also focusing on making the technology more accessible to healthcare providers in developing countries, where early detection resources are often limited.''',
                'featured_image': 'https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=800&h=400&fit=crop',
                'tags': ['technology', 'healthcare', 'AI', 'medical', 'innovation']
            },
            {
                'title': 'Climate Change Summit Yields Historic Agreement',
                'summary': 'World leaders reach unprecedented consensus on carbon emission reduction targets, marking a turning point in global climate action.',
                'content': '''In a landmark decision at the Global Climate Summit, 195 countries have committed to the most ambitious carbon reduction targets in history. The agreement, dubbed the "Green Future Pact," establishes binding commitments to achieve net-zero emissions by 2040, ten years ahead of previous targets.

The summit, held in Geneva, brought together heads of state, environmental scientists, and business leaders for five days of intensive negotiations. The final agreement includes specific measures for renewable energy investment, reforestation programs, and technology transfer to developing nations.

"This is the moment when the world finally came together to address the climate crisis with the urgency it demands," said UN Secretary-General Maria Santos. The agreement includes a $2 trillion global fund to support developing countries in their transition to clean energy.

Key provisions of the pact include mandatory renewable energy quotas, carbon pricing mechanisms, and strict penalties for countries that fail to meet their targets. The agreement also establishes a global monitoring system to track progress and ensure accountability.

Environmental groups have praised the agreement while acknowledging the challenges ahead. "The hard work begins now," said Green Alliance director Tom Mitchell. "Implementation will require unprecedented cooperation and commitment from all stakeholders."

The business community has responded positively, with many major corporations announcing accelerated sustainability initiatives. Stock markets have already begun to reflect the shift, with clean energy companies seeing significant gains while fossil fuel stocks decline.''',
                'featured_image': 'https://images.unsplash.com/photo-1611273426858-450d8e3c9fce?w=800&h=400&fit=crop&crop=center',
                'tags': ['climate', 'environment', 'politics', 'global', 'sustainability']
            },
            {
                'title': 'Space Tourism Reaches New Milestone with Commercial Moon Flights',
                'summary': 'First civilian crew successfully completes lunar orbit mission, opening new era of accessible space exploration for private citizens.',
                'content': '''Space tourism has reached an unprecedented milestone with the successful completion of the first commercial lunar orbit mission. The seven-day journey carried four civilian passengers around the Moon, marking a new era in space exploration accessibility.

The mission, operated by Stellar Voyages, launched from Kennedy Space Center aboard their next-generation spacecraft "Luna Pioneer." The crew included a tech entrepreneur, a professional athlete, an artist, and a retired teacher, demonstrating that space travel is no longer limited to professional astronauts.

"Seeing Earth from lunar distance was absolutely transformative," said mission participant Jennifer Chen, a software engineer from San Francisco. "It puts everything into perspective and makes you realize how precious and fragile our planet really is."

The spacecraft used advanced propulsion technology and safety systems developed over the past decade. Multiple redundant life support systems and emergency protocols ensured passenger safety throughout the journey. The crew underwent six months of training before the mission.

This successful mission paves the way for regular commercial lunar flights, with Stellar Voyages planning monthly trips starting next year. The cost per passenger is currently $50 million, but the company expects prices to decrease significantly as operations scale up.

Other space tourism companies are now accelerating their own lunar programs. Industry experts predict that by 2030, thousands of civilians will have experienced lunar orbit flights, fundamentally changing humanity's relationship with space exploration.

The mission also conducted several scientific experiments, including studies on the effects of lunar gravity on the human body and observations of deep space phenomena impossible to see from Earth.''',
                'featured_image': 'https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?w=800&h=400&fit=crop',
                'tags': ['space', 'tourism', 'technology', 'exploration', 'lunar']
            },
            {
                'title': 'Breakthrough in Quantum Computing Solves Traffic Optimization',
                'summary': 'Scientists use quantum algorithms to reduce urban traffic congestion by 40%, revolutionizing city transportation systems worldwide.',
                'content': '''A revolutionary application of quantum computing has successfully reduced traffic congestion in major cities by up to 40%. The breakthrough comes from a collaboration between quantum computing researchers and urban planners who developed algorithms capable of optimizing traffic flow in real-time.

The quantum traffic management system processes millions of variables simultaneously, including weather conditions, construction zones, accidents, events, and individual vehicle patterns. Unlike traditional traffic systems that react to congestion after it occurs, this quantum system predicts and prevents traffic jams before they form.

Tokyo became the first city to implement the full quantum traffic system, with remarkable results. During the three-month pilot program, average commute times decreased by 35%, fuel consumption dropped by 25%, and air pollution levels in the city center fell by 20%.

"The quantum system can calculate optimal routes for every vehicle in the city simultaneously," explained Dr. Robert Kim, lead researcher on the project. "It's like having a chess grandmaster playing millions of games at once, finding the perfect move for each one."

The system works by placing quantum sensors throughout the city that communicate with a central quantum computer. The computer continuously recalculates optimal traffic light timing, suggests alternate routes to drivers, and coordinates with public transportation systems to reduce overall congestion.

Following Tokyo's success, London, New York, and Singapore have announced plans to implement quantum traffic systems. The technology requires significant infrastructure investment but promises to pay for itself through reduced fuel costs and increased productivity.

Environmental groups are particularly excited about the technology's potential to reduce carbon emissions from transportation, which accounts for nearly 30% of global greenhouse gas emissions.''',
                'featured_image': 'https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=800&h=400&fit=crop',
                'tags': ['quantum computing', 'transportation', 'urban planning', 'technology', 'environment']
            },
            {
                'title': 'Marine Biologists Discover New Deep Sea Species',
                'summary': 'Exploration of Pacific Ocean trenches reveals dozens of previously unknown species, shedding light on deep-sea ecosystems.',
                'content': '''A groundbreaking deep-sea expedition has discovered 47 new species in the Mariana Trench, the deepest part of the world's oceans. The three-month research mission used cutting-edge submersibles and remote-operated vehicles to explore previously inaccessible depths.

Among the most remarkable discoveries is a new species of bioluminescent jellyfish that can survive at pressures 1,000 times greater than at sea level. The creature, temporarily named "Abyssal Aurora," produces spectacular light displays that researchers believe are used for communication in the pitch-black depths.

The expedition also found new species of deep-sea fish, crustaceans, and microorganisms that have adapted to extreme conditions. Many of these creatures have developed unique survival mechanisms, including specialized proteins that prevent their cells from being crushed by immense pressure.

"Each new species we discover teaches us something fundamental about life's ability to adapt and survive," said marine biologist Dr. Elena Rodriguez, who led the expedition. "These creatures have been evolving in isolation for millions of years, developing characteristics we never imagined possible."

The research has important implications for understanding climate change, as deep-sea organisms play crucial roles in ocean carbon cycles. Some of the newly discovered bacteria show promise for biotechnology applications, including the development of new medicines and industrial processes.

The expedition used advanced DNA sequencing technology to analyze samples in real-time, allowing researchers to identify new species immediately. This technological advancement has revolutionized marine biology, enabling faster and more comprehensive species identification.

Conservation groups emphasize the importance of protecting these newly discovered ecosystems before they can be damaged by deep-sea mining or pollution. The discoveries highlight how much we still don't know about our own planet's biodiversity.''',
                'featured_image': 'https://images.unsplash.com/photo-1583212292454-1fe6229603b7?w=800&h=400&fit=crop',
                'tags': ['marine biology', 'discovery', 'ocean', 'species', 'science']
            },
            {
                'title': 'Renewable Energy Storage Breakthrough Changes the Game',
                'summary': 'New battery technology stores renewable energy for months, solving the intermittency problem that has limited clean energy adoption.',  
                'content': '''Scientists have developed a revolutionary battery technology that can store renewable energy for months without significant loss, potentially solving the biggest challenge facing clean energy adoption. The new "molecular battery" system can store energy from solar and wind sources for up to six months with 95% efficiency.

The breakthrough comes from a team at the Institute for Advanced Energy Research, who developed a novel approach using engineered molecules that can hold electrical charge in stable chemical bonds. Unlike traditional batteries that gradually lose charge over time, these molecular batteries maintain their energy storage capacity for extended periods.

"This technology eliminates the need for backup fossil fuel plants," said Dr. Michael Torres, the project's lead scientist. "Cities and countries can now rely entirely on renewable energy, storing excess production during sunny or windy periods for use during calm or cloudy weather."

The molecular batteries are also significantly smaller and lighter than current storage solutions. A system capable of powering a city of 100,000 people for a week occupies roughly the same space as a shipping container. The technology is also environmentally friendly, using abundant materials and producing no toxic waste.

Several countries have already expressed interest in implementing large-scale molecular battery systems. Denmark plans to power its entire electrical grid with renewable energy and molecular battery storage by 2028. Similar projects are being planned in Costa Rica, Iceland, and New Zealand.

The economic implications are enormous. Energy companies predict that the technology will make renewable energy cheaper than fossil fuels within five years. The global shift to renewable energy storage is expected to create millions of new jobs while dramatically reducing carbon emissions.

Manufacturing of the molecular batteries is expected to begin next year, with the first commercial installations planned for 2026.''',
                'featured_image': 'https://images.unsplash.com/photo-1466611653911-95081537e5b7?w=800&h=400&fit=crop',
                'tags': ['renewable energy', 'battery', 'technology', 'sustainability', 'innovation']
            }
        ]
        
        created_count = 0
        
        for i, article_data in enumerate(sample_articles):
            # Create article with staggered publication dates
            published_date = timezone.now() - timedelta(days=random.randint(1, 30))
            
            article = Article.objects.create(
                title=article_data['title'],
                slug=slugify(article_data['title']),
                summary=article_data['summary'],
                content=article_data['content'],
                featured_image=article_data['featured_image'],
                published_at=published_date,
                is_published=True,
                tags=article_data['tags']
            )
            
            created_count += 1
            self.stdout.write(f"Created article: {article.title}")
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {created_count} sample articles!')
        )