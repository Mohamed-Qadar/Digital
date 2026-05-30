import io
import os

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from core.models import Project, Service, SiteSettings


def create_placeholder_image(title, color):
    img = Image.new('RGB', (800, 500), color)
    draw = ImageDraw.Draw(img)
    draw.rectangle([50, 50, 750, 450], outline=(255, 255, 255, 128), width=2)
    draw.text((400, 250), title[:20], fill=(255, 255, 255), anchor='mm')
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    return ContentFile(buffer.getvalue(), name=f'{title.lower().replace(" ", "-")}.png')


class Command(BaseCommand):
    help = 'Seed demo data for HelFursad portfolio site'

    def handle(self, *args, **options):
        self.stdout.write('Seeding demo data...')

        SiteSettings.objects.update_or_create(pk=1, defaults={
            'tagline': "Driving Somalia's Digital Transformation",
            'about_summary': (
                'HelFursad is a technology company dedicated to building innovative digital '
                'solutions for businesses, students, and organizations across Somalia and beyond. '
                'We combine modern engineering practices with local insight to create impactful '
                'and scalable products.'
            ),
            'about_full': '',
            'mission': (
                'To empower communities and organizations through accessible, reliable, '
                'and innovative technology solutions.'
            ),
            'vision': (
                "To become a leading force in Somalia's digital transformation by creating "
                'technology that drives growth, opportunity, and innovation.'
            ),
            'email': 'hello@helfursad.com',
            'phone': '+252 61 000 0000',
            'address': 'Mogadishu, Somalia',
            'linkedin_url': 'https://linkedin.com/company/helfursad',
            'github_url': 'https://github.com/helfursad',
            'twitter_url': 'https://twitter.com/helfursad',
            'stat_projects': 10,
            'stat_users': 1000,
            'stat_uptime': '99.9%',
            'stat_support': '24/7',
        })
        self.stdout.write(self.style.SUCCESS('  Site settings created.'))

        Service.objects.all().delete()
        services_data = [
            {
                'title': 'Web Development',
                'description': (
                    'Custom websites, web applications, and enterprise platforms '
                    'tailored to your business needs.'
                ),
                'icon': 'bi-globe2',
                'order': 1,
            },
            {
                'title': 'Mobile App Development',
                'description': (
                    'Modern Android and cross-platform mobile applications '
                    'with seamless user experiences.'
                ),
                'icon': 'bi-phone',
                'order': 2,
            },
            {
                'title': 'Cloud Solutions',
                'description': (
                    'Secure cloud infrastructure, deployment automation, '
                    'and server management services.'
                ),
                'icon': 'bi-cloud-arrow-up',
                'order': 3,
            },
            {
                'title': 'AI & Automation',
                'description': (
                    'AI-powered solutions, intelligent chatbots, workflow automation, '
                    'and data-driven systems.'
                ),
                'icon': 'bi-robot',
                'order': 4,
            },
            {
                'title': 'Custom Software Development',
                'description': (
                    'End-to-end software solutions designed specifically '
                    'for your organization.'
                ),
                'icon': 'bi-code-slash',
                'order': 5,
            },
        ]
        for data in services_data:
            Service.objects.create(**data)
        self.stdout.write(self.style.SUCCESS(f'  {len(services_data)} services created.'))

        Project.objects.all().delete()
        projects_data = [
            {
                'title': 'SomTrade Platform',
                'short_description': 'E-commerce marketplace connecting Somali businesses with buyers nationwide.',
                'description': (
                    'SomTrade is a full-featured e-commerce platform designed specifically for '
                    'the Somali market. It supports multiple vendors, mobile money payments, '
                    'and delivery tracking across major cities.\n\n'
                    'Built with scalability in mind, the platform handles thousands of daily '
                    'transactions and provides real-time inventory management for sellers.'
                ),
                'tech_stack': 'Django, React, PostgreSQL, Redis',
                'project_url': 'https://example.com/somtrade',
                'is_featured': True,
                'order': 1,
                'color': (11, 29, 58),
            },
            {
                'title': 'HealthConnect Somalia',
                'short_description': 'Telemedicine app connecting patients with doctors across Somalia.',
                'description': (
                    'HealthConnect enables remote medical consultations, appointment scheduling, '
                    'and prescription management. The app serves both urban and rural communities '
                    'with offline-capable features.\n\n'
                    'Integrated with local pharmacy networks for seamless medication delivery.'
                ),
                'tech_stack': 'Flutter, Django REST, Firebase, PostgreSQL',
                'project_url': 'https://example.com/healthconnect',
                'is_featured': True,
                'order': 2,
                'color': (59, 158, 255),
            },
            {
                'title': 'EduSom Learning Hub',
                'short_description': 'Online learning platform for Somali students and professionals.',
                'description': (
                    'EduSom provides video courses, interactive quizzes, and progress tracking '
                    'in both Somali and English. The platform supports live classes and '
                    'certificate generation.\n\n'
                    'Used by over 5,000 students across Somalia and the diaspora.'
                ),
                'tech_stack': 'Next.js, Node.js, MongoDB, AWS',
                'github_url': 'https://github.com/helfursad/edusom',
                'is_featured': True,
                'order': 3,
                'color': (245, 166, 35),
            },
            {
                'title': 'AgriTrack Dashboard',
                'short_description': 'Farm management system for agricultural cooperatives.',
                'description': (
                    'AgriTrack helps farming cooperatives manage crops, track yields, '
                    'monitor weather data, and connect with buyers. Features include '
                    'GPS field mapping and SMS alerts for farmers without smartphones.'
                ),
                'tech_stack': 'Vue.js, Django, PostgreSQL, Leaflet',
                'is_featured': False,
                'order': 4,
                'color': (34, 139, 34),
            },
            {
                'title': 'PayFlow Mobile',
                'short_description': 'Mobile payment gateway integrating local and international providers.',
                'description': (
                    'PayFlow provides a unified API for processing mobile money, card payments, '
                    'and bank transfers. Built with PCI compliance and fraud detection.'
                ),
                'tech_stack': 'React Native, FastAPI, PostgreSQL, Docker',
                'project_url': 'https://example.com/payflow',
                'is_featured': False,
                'order': 5,
                'color': (75, 0, 130),
            },
            {
                'title': 'CityServe Portal',
                'short_description': 'Municipal services portal for citizens to access government services online.',
                'description': (
                    'CityServe digitizes municipal services including permit applications, '
                    'tax payments, and complaint filing. Available in Somali, Arabic, and English '
                    'with accessibility features.'
                ),
                'tech_stack': 'Django, Bootstrap, PostgreSQL, Nginx',
                'is_featured': False,
                'order': 6,
                'color': (0, 100, 150),
            },
        ]

        os.makedirs(os.path.join(settings.MEDIA_ROOT, 'projects'), exist_ok=True)

        for data in projects_data:
            color = data.pop('color')
            project = Project(**data)
            image_file = create_placeholder_image(project.title, color)
            project.image.save(image_file.name, image_file, save=True)

        self.stdout.write(self.style.SUCCESS(f'  {len(projects_data)} projects created.'))
        self.stdout.write(self.style.SUCCESS('Demo data seeded successfully!'))
