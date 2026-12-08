
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        return [
            # الصفحات الرئيسية
            'index',
            'about',
            'contact',

            # المقالات والدراسات
            'firstpage',
            'administrativereform',
            'reformmethodology',
            'Notesreform',
            'studyOfUS',
            'studysingapore',
            'rwanda_study',
            'china_study',
            'malaysia_study',
            'jor_study',
            'features_of_administrative_reform_in_yemen',
            'comprehensive_reform',
            'administrative_raw',
            'administrative_reform2',
            'administrative_law_in_yemen',
            'global_management_reform',
            'future_fo_reforming_administrative_law_in_yemen',
            'legal_reform',
            'evolution_of_public_administration',
            'stages_of_legislative_reform',
            'legislative_reform_in_the_world',
            'legal_reform_in_yemen',
            'general_administration_in_yemen',

            # الدراسات الاقتصادية والإدارية الحديثة
            'current_economic_situation',
            'the_existing_social_situation',
            'the_influence_of_the_bureaucratic_apparatus_on_administrative_reform',
            'public_finance_and_economic_construction',
            'financial_reform_in_countries',
            'financial_reform_in_yemen',
            'future_of_financial_reform_in_yemen',
            'the_private_sector_inyemen',
            'role_of_the_private_sector_in_world',
            'role_of_the_private_sector_in_development_in_yemen',
            'future_of_private_sector_in_Yemen',
            'E-Government',
            'implementing_e-government',
            'global_experiences_in_egovernment',
            'information_and_communications_technology_in_Yemen',
            'implementing_e-government_in_Yemen',
            'future_of_eGovernment_Yemen',

            # صفحات المنشورات
            'publications',
            'books',
            'patrols',
            'osus',

            # مقالات مجلة أسس
            'journal_studies',
            'social_market_economy',
            'agricultural_renaissance_in_yemen',
            'judiciary_in_yemen',
            'jobs_in_yemen',
            'hygiene_and_solid_waste_management',
            'educational_system_in_yemen',
            'begging_phenomenon_in_yemen',
            'local_governance_in_yemen',
            'effectiveness_of_the_judicial_and_oversight_system_in_yemen',
            'social_health_insurance_in_yemen',
            'dual_functional_for_administrative',
            'technical_education_and_vocational_training_in_yemen',
            'overlap_and_encroachment_in_tasks_and_competencies',
            'the_judicial_system',
            'civil_society_organizations',
            'moroccan_higher_education_in_economic_development',
            'economic_empowerment',
            'water_security_in_yemen',
            'international_organizations_and_their_developmental_role',
            'educational_quality_in_the_finnish_experience',
            'food_security_in_yemen',
            'business_families_and_their_role_in_the_economic_development_of_society',
            'government_digital_transformation_in_yemen',
            'the_political_economy_in_yemen',
            'arabs_and_muslims_in_the_years_of_wandering',
            'food_and_food_products_in_switzerland',
            'covenant_of_Imam_Ali_to_Malik',
            'integrating_modern_cost_systems_lean_production',
            'the_rules_of_administration_and_politics',
            'consumer_culture_and_its_economic_repercussions',
            'urban_planning_in_yemen_in_light_of_global_experiences',

            # الإنفوغراف والموشن جرافيك
            'infographs',
            'motion_graphics',
        ]

    def location(self, item):
        return reverse(item)