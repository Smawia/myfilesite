from django.shortcuts import redirect, render
from django.http import FileResponse, HttpResponse, JsonResponse, Http404
from django.contrib import messages
from .models import Contacts
from .models import Studies
from comments.models import Publish
from comments.models import Comments
from comments.forms import DocumentForm
from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q  # لاستعمال البحث المتقدم
from django.http import FileResponse
import os
from django.conf import settings
import json
from .utils import infographs

def serve_pdf(request, filename):
    # تحديد مسار الملف داخل MEDIA_ROOT
    file_path = os.path.join(settings.MEDIA_ROOT, filename)

    # التحقق من وجود الملف
    if not os.path.exists(file_path):
        return HttpResponse("الملف غير موجود", status=404)

    # الحصول على نوع العملية من طلب GET (تحميل أو عرض)
    action = request.GET.get('action', 'download')  # القيمة الافتراضية هي "download"

    try:
        with open(file_path, 'rb') as file:
            file_content = file.read()

        response = HttpResponse(file_content, content_type='application/pdf')

        if action == 'view':
            response['Content-Disposition'] = f'inline; filename="{filename}"'
        else:
            response['Content-Disposition'] = f'attachment; filename="{filename}"'

        return response
    except Exception as e:
        return HttpResponse(f"حدث خطأ أثناء معالجة الملف: {str(e)}", status=500)

# إنشاء الفيوز باستخدام الدالة العامة
def download_or_view_file(request):
    return serve_pdf(request, 'Future Vision for Administrative Reform.pdf')

def download_or_view_patrols(request):
    return serve_pdf(request, 'Osus-(Vol.1)-01.pdf')

def download_or_view_second_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.1)-02.pdf')

def download_or_view_third_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.1)-03.pdf')

def download_or_view_fourth_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.1)-04.pdf')

def download_or_view_fifth_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.2)-05.pdf')

def download_or_view_sixth_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.2)-06.pdf')

def download_or_view_seventh_ossus(request):
    return serve_pdf(request, 'Osus-(Vol.2)-07.pdf')

def view_osus_content(requst):
    return serve_pdf(requst, 'osus-2025-03-issue-contents.pdf')
def view_osus_second_content(requst):
    return serve_pdf(requst, 'osus-2025-06-issue-contents.pdf')

def view_osus_third_content(requst):
    return serve_pdf(requst, 'third-osus-2025-09-issue-contents.pdf')

def view_osus_fourth_content(requst):
    return serve_pdf(requst, 'fourth-osus-2025-12-issue-contents.pdf')

def view_osus_fifth_content(requst):
    return serve_pdf(requst, 'fifth-osus-2026-4-issue-contents.pdf')

def view_osus_sixth_content(requst):
    return serve_pdf(requst, 'sixth-osus-2026-8-issue-contents.pdf')

def view_osus_seventh_content(requst):
    return serve_pdf(requst, 'seventh-osus-2026-12-issue-contents.pdf')

def index(request):
    videos = [
        {
            "url": "/studies/31/",
            "video": "vj6Lhgzd3vU",
            "date": "2026-12-21",
            "subject": "كيف تحوّلت فيتنام من الفقر والمجاعة إلى قوة اقتصادية؟ قصة نهضة مذهلة!"
        },
        {
            "url": "/studies/30/",
            "video": "DGTyAOczdPo",
            "date": "2026-11-28",
            "subject": "كيف أصبحت أمريكا القوة الاقتصادية الأولى في العالم؟ السر وراء الهيمنة الاقتصادية!"
        },
        {
            "url": "/studies/29/",
            "video": "Dg_huWI9H1A",
            "date": "2026-11-15",
            "subject": "من الإبادة الجماعية إلى النهضة الاقتصادية.. كيف تغيرت رواندا؟"
        },
    ]

    return render(request,'pages/index.html',{"data": videos})

def about(request):
    return render(request,'pages/about.html')

def studies(request):
    query = request.GET.get('q', '')  # كلمة البحث
    db_results = Studies.objects.all()

    if query:
        db_results = db_results.filter(Q(subject__icontains=query))

    # تحويل نتائج DB إلى قائمة مع توحيد الحقول
    combined_results = [
        {
            'subject': item.subject,
            'url': item.url,
            'image': item.image,  # ImageField من DB
            'publish_date': item.publish_date,
            'from_db': True
        }
        for item in db_results
    ]
    # القوائم الثابتة
    issue_one = [
        {'subject': 'اقتصاد السوق الاجتماعي', 'url': 'SocialMarketEconomy', 'image': 'Journal-01-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'النهضة الزراعية في اليمن', 'url': 'AgriculturalRenaissanceInYemen', 'image': 'Journal-02-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'النظام التعليمي في اليمن', 'url': 'EducationalSystemInYemen', 'image': 'Journal-03-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'القضاء في اليمن', 'url': 'JudiciaryInYemen', 'image': 'Journal-04-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject':'الوظائف في اليمن', 'url': 'JobsInYemen', 'image': 'Journal-05-index.jpg', 'date': '20 مارس  2025', 'from_db': ' False'},
        {'subject': 'النظافة وإدارة النفايات الصلبة', 'url': 'HygieneAndSolidWasteManagement', 'image': 'Journal-06-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
    ]

    issue_two = [
        {'subject': 'ظاهرة التسول في اليمن', 'url': 'BeggingPhenomenonInYemen', 'image': 'Journal-7-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},
        {'subject': 'الإدارة المحلية في اليمن', 'url': 'LocalGovernanceInYemen', 'image': 'Journal-8.png', 'date': '15 يونيو  2025', 'from_db': False},   
        {'subject': 'فاعلية المنظومة العدلية والرقابية في اليمن', 'url': 'EffectivenessOfTheJudicialAndOversightSystemInYemen', 'image': 'Journal-9-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},
        {'subject': 'التأمين الصحي الاجتماعي في اليمن', 'url': 'SocialHealthInsuranceInYemen', 'image': 'Journal-10-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},   
    ]

    issue_three = [
        {'subject': 'أثر الازدواج الوظيفي للقيادة الإدارية على جودة اتخاذ القرار والعمل المؤسسي', 'url': 'DualFunctionalForAdministrative', 'image': 'Journal-11-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'التعليم الفني والتدريب المهني في اليمن', 'url': 'TechnicalEducationAndVocationalTrainingInYemen', 'image': 'Journal-12-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'التداخل والتجاوز في المهام والاختصاصات في الإدارة العامة باليمن', 'url': 'OverlapAndEncroachmentInTasksAndCompetencies', 'image': 'Journal-13-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'المنظومة العدلية', 'url': 'TheJudicialSystem', 'image': 'Journal-14.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'دور منظمات المجتمع المدني في التنمية المحلية', 'url': 'TheRoleOfCivilSocietyOrganizationsInLocalDevelopment', 'image': 'Journal-15-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'أي دور للتعليم العالي بالمغرب في التنمية الاقتصادية', 'url': 'MoroccanHigherEducationInEconomicDevelopment', 'image': 'Journal-16-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False}
    ]

    issue_four = [
        {'subject': 'التمكين الاقتصادي والاكتفاء الذاتي في اليمن', 'url': 'EconomicEmpowerment', 'image': 'Journal-17-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'الأمن المائي في اليمن', 'url': 'WaterSecurityInYemen', 'image': 'Journal-18-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'المنظمات الدولية ودورها التنموي', 'url': 'InternationalOrganizationsandTheirDevelopmentalRole', 'image': 'Journal-19-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False},
        {'subject': 'جودة التعليم في التجربة الفنلندية', 'url': 'EducationalQualityintheFinnishExperience', 'image': 'Journal-20-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'الأمن الغذائي في اليمن', 'url': 'FoodSecurityInYemen', 'image': 'Journal-21-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
    ]

    issue_five = [
        {'subject': 'الأسر المنتجة ودورها في التنمية الاقتصادية للمجتمع', 'url': 'BusinessFamiliesAndTheirRoleInTheEconomicDevelopmentOfSociety', 'image': 'business_families_journal-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'التحول الرقمي الحكومي في الیمن', 'url': 'GovernmentDigitalTransformationInYemen', 'image': 'government_digital_transformation_in_yemen-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'الاقتصاد السياسي في اليمن', 'url': 'ThePoliticalEconomyInYemen', 'image': 'political_economy_in_yemen-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'العرب والمسلمون في سنوات التَيه', 'url': 'ArabsAndMuslimsInTheYearsOfWandering', 'image': 'arabs_and_muslims_in_the_years_of_wandering-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'الأكل والمنتجات الغذائية في سويسرا', 'url': 'FoodAndFoodProductsInSwitzerland ', 'image': 'food_and_food_products_in_switzerland-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
    ]

    # إضافة القوائم الثابتة بعد البحث فيها
    if query:
        for item in issue_one + issue_two + issue_three + issue_four + issue_five:
            if query in item['subject']:
                combined_results.append({
                    'subject': item['subject'],
                    'url': item['url'],
                    'image': item['image'],  # مسار داخل static
                    'publish_date': item['date']
                })

    # Pagination
    page_number = request.GET.get('page')
    paginator = Paginator(combined_results, 12)
    page_obj = paginator.get_page(page_number)

    return render(request, 'pages/studies.html', {'page': page_obj, 'query': query})

def contact(request):
    sugg = None
    email = None
    if request.method == 'POST' and 'sub' in request.POST:
        if 'ta' in request.POST: sugg = request.POST['ta']
        else: messages.error(request,'قم بادخال مقترحك ')
        if 'email' in request.POST: email = request.POST['email']
        else: messages.error(request,'قم بادخال إيميلك ')

        if sugg and email:
            contact = Contacts()
            contact.suggestion = sugg
            contact.email = email
            contact.save()
            messages.success(request, 'تم اضافة مقترحك')
            return render(request,'pages/contact.html')
        else:
            messages.error(request, 'تحقق من وجود حقول فارغة')
    return render(request,'pages/contact.html')

def patrols(request):
    typeData = 'patrols'
    context = None

    context = {
        'posts':Publish.objects.all().filter(type=typeData)
    }
    return render(request,'pages/patrols.html',context)


def showDetailStudies(request):
    name = None
    email = None
    comment = None

    if request.method == 'POST' and 'send' in request.POST:
        if 'name' in request.POST: name = request.POST['name']
        else: messages.error(request, 'خطأ في الاسم')

        if 'email' in request.POST: email = request.POST['email']
        else: messages.error(request, 'خطأ في الإيميل')

        if 'comment' in request.POST: comment = request.POST['comment']

        if name and email and comment:
            new_comment = Comments()
            new_comment.name = name
            new_comment.email = email
            new_comment.comment = comment
            new_comment.type = 'studies'
            new_comment.save()
            messages.success(request, 'تم إضافة التعليق بنجاح')
            context = {
                'comments': Comments.objects.all().filter(type='studies')
             }
        else:
            messages.error(request, 'تحقق من وجود حقول فارغة')
        return render(request,'pages/showDetailStudies.html',context)
    else:
        context = {
                'comments': Comments.objects.all().filter(type='studies')
             }
        return render(request,'pages/showDetailStudies.html',context)

def pushStudyPost(request):
    publish = None
    file_up = None
    file_up2 = None
    type = None
    
    if request.method == 'POST' and 'send' in request.POST:
        if request.user.is_authenticated:
            if 'publish' in request.POST: publish = request.POST['publish']
            if 'type' in request.POST: type = request.POST['type']
            file_up = DocumentForm(request.POST, request.FILES)
            file_up2 = DocumentForm(request.POST, request.FILES)
            if file_up.is_valid() and file_up2.is_valid():

                if  publish and file_up and type and file_up2:
                    new_publish = Publish()
                    new_publish.post = publish
                    new_publish.user_id = request.user
                    if request.user.is_superuser == True:
                        new_publish.is_allowed = True
                    else:
                        new_publish.is_allowed = False
                    new_publish.file = request.FILES['docfile']
                    new_publish.file2 = request.FILES['docfile2']
                    new_publish.type = type
                    new_publish.save()
                    messages.success(request, 'تم إضافة المنشور بنجاح')
                    return render(request,'pages/pushStudyPost.html')
                else:
                    messages.error(request, 'تحقق من وجود حقل فارغة')
                    return render(request,'pages/pushStudyPost.html')
            else:
                messages.error(request, 'تحقق من وجود حقل فارغة')
                return render(request,'pages/pushStudyPost.html')
        
    else:
        return render(request,'pages/pushStudyPost.html')
    
def pushPatrolPost(request):
    publish = None
    file_up = None
    file_up2 = None
    type = None
    
    if request.method == 'POST' and 'send' in request.POST:
        if request.user.is_authenticated:
            if 'publish' in request.POST: publish = request.POST['publish']
            if 'type' in request.POST: type = request.POST['type']
            file_up = DocumentForm(request.POST, request.FILES)
            file_up2 = DocumentForm(request.POST, request.FILES)
            if file_up.is_valid():

                if  publish and file_up and file_up2 and type:
                    new_publish = Publish()
                    new_publish.post = publish
                    new_publish.user_id = request.user
                    if request.user.is_superuser == True:
                        new_publish.is_allowed = True
                    else:
                        new_publish.is_allowed = False
                    new_publish.file = request.FILES['docfile']
                    new_publish.file2 = request.FILES['docfile2']
                    new_publish.type = type
                    new_publish.save()
                    messages.success(request, 'تم إضافة المنشور بنجاح')
                    return render(request,'pages/pushPatrolPost.html')
                else:
                    messages.error(request, 'تحقق من وجود حقل فارغة')
                    return render(request,'pages/pushPatrolPost.html')
            else:
                messages.error(request, 'تحقق من وجود حقل فارغة')
                return render(request,'pages/pushPatrolPost.html')
        
    else:
        return render(request,'pages/pushPatrolPost.html')
    
def showDetailPatrols(request):
    name = None
    email = None
    comment = None

    if request.method == 'POST' and 'send' in request.POST:
        if 'name' in request.POST: name = request.POST['name']
        else: messages.error(request, 'خطأ في الاسم')

        if 'email' in request.POST: email = request.POST['email']
        else: messages.error(request, 'خطأ في الإيميل')

        if 'comment' in request.POST: comment = request.POST['comment']

        if name and email and comment:
            new_comment = Comments()
            new_comment.name = name
            new_comment.email = email
            new_comment.comment = comment
            new_comment.type = 'patrols'
            new_comment.save()
            messages.success(request, 'تم إضافة التعليق بنجاح')
            context = {
                'comments': Comments.objects.all().filter(type='patrols')
             }
        else:
            messages.error(request, 'تحقق من وجود حقول فارغة')
        return render(request,'pages/showDetailPatrols.html',context)
    else:
        context = {
                'comments': Comments.objects.all().filter(type='patrols')
             }
        return render(request,'pages/showDetailPatrols.html',context)

def showDetailNews(request):
    name = None
    email = None
    comment = None

    if request.method == 'POST' and 'send' in request.POST:
        if 'name' in request.POST: name = request.POST['name']
        else: messages.error(request, 'خطأ في الاسم')

        if 'email' in request.POST: email = request.POST['email']
        else: messages.error(request, 'خطأ في الإيميل')

        if 'comment' in request.POST: comment = request.POST['comment']

        if name and email and comment:
            new_comment = Comments()
            new_comment.name = name
            new_comment.email = email
            new_comment.comment = comment
            new_comment.type = 'news'
            new_comment.save()
            messages.success(request, 'تم إضافة التعليق بنجاح')
            context = {
                'comments': Comments.objects.all().filter(type='news')
             }
        else:
            messages.error(request, 'تحقق من وجود حقول فارغة')
        return render(request,'pages/showDetailNews.html',context)
    else:
        context = {
                'comments': Comments.objects.all().filter(type='news')
             }
        return render(request,'pages/showDetailNews.html',context)
   
def pushNewsPost(request):
    publish = None
    file_up = None
    file_up2 = None
    type = None
    
    if request.method == 'POST' and 'send' in request.POST:
        if request.user.is_authenticated:
            if 'publish' in request.POST: publish = request.POST['publish']
            if 'type' in request.POST: type = request.POST['type']
            file_up = DocumentForm(request.POST, request.FILES)
            file_up2 = DocumentForm(request.POST, request.FILES)
            if file_up.is_valid():
                if  publish and file_up and file_up2 and type:
                    new_publish = Publish()
                    new_publish.post = publish
                    new_publish.user_id = request.user
                    if request.user.is_superuser == True:
                        new_publish.is_allowed = True
                    else:
                        new_publish.is_allowed = False
                    new_publish.file = request.FILES['docfile']
                    new_publish.file2 = request.FILES['docfile2']
                    new_publish.type = type
                    new_publish.save()
                    messages.success(request, 'تم إضافة المنشور بنجاح')
                    return render(request,'pages/pushNewsPost.html')
                else:
                    messages.error(request, 'تحقق من وجود حقل فارغة')
                    return render(request,'pages/pushNewsPost.html')
            else:
                messages.error(request, 'تحقق من وجود حقل فارغة')
                return render(request,'pages/pushNewsPost.html')
        
    else:
        return render(request,'pages/pushNewsPost.html')
    
def firstpage(request):
    return render(request,'pages/firstpage.html')

def administrative_reform(request):
    return render(request,'pages/administrative_reform.html')

def reform_methodology(request):
    return render(request,'pages/reform_methodology.html')

def Notes_reform(request):
    return render(request,'pages/Notes_reform.html')

def study_of_US(request):
    return render(request,'pages/studyUS.html')

def studysingapore(request):
    return render(request,'pages/study_singapore.html')

def rwanda_study(request):
    return render(request,'pages/rwanda_study.html')

def china_study(request):
    return render(request,'pages/china_study.html')

def malaysia_study(request):
    return render(request,'pages/malaysia_study.html')

def jor_study(request):
    return render(request,'pages/jor_study.html')

def features_of_administrative_reform_in_yemen(request):
    return render(request,'pages/features_of_administrative_reform_in_yemen.html')

def comprehensive_reform(request):
    return render(request,'pages/comprehensive_reform.html')

def administrative_raw(request):
    return render(request,'pages/administrative_raw.html')

def administrative_reform2(request):
    return render(request,'pages/administrative_reform2.html')

def administrative_law_in_yemen(request):
    return render(request,'pages/administrative_law_in_yemen.html')

def global_management_reform(request):
    return render(request,'pages/global_management_reform.html')

def future_fo_reforming_administrative_law_in_yemen(request):
    return render(request,'pages/future_fo_reforming_administrative_law_in_yemen.html')

def legal_reform(request):
    return render(request,'pages/legal_reform.html')

def evolution_of_public_administration(request):
    return render(request,'pages/evolution_of_public_administration.html')

def stages_of_legislative_reform(request):
    return render(request,'pages/stages_of_legislative_reform.html')

def legislative_reform_in_the_world(request):
    return render(request,'pages/legislative_reform_in_the_world.html')

def legal_reform_in_yemen(request):
    return render(request,'pages/legal_reform_in_yemen.html')

def general_administration_in_yemen(request):
    return render(request,'pages/general_administration_in_yemen.html')

def books(request):
    return render(request,'pages/books.html')

def current_economic_situation(request):
    return render(request,'pages/current_economic_situation.html')

def the_existing_social_situation(request):
    return render(request,'pages/the_existing_social_situation.html')

def the_influence_of_the_bureaucratic_apparatus_on_administrative_reform(request):
    return render(request,'pages/the_influence_of_the_bureaucratic_apparatus_on_administrative_reform.html')

def public_finance_and_economic_construction(request):
    return render(request,'pages/public_finance_and_economic_construction.html')

def financial_reform_in_countries(request):
    return render(request,'pages/financial_reform_in_countries.html')

def financial_reform_in_yemen(request):
    return render(request,'pages/financial_reform_in_yemen.html')

def future_of_financial_reform_in_yemen(request):
    return render(request,'pages/future_of_financial_reform_in_yemen.html')

def the_private_sector_inyemen(request):
    return render(request,'pages/the_private_sector_inyemen.html')

def role_of_the_private_sector_in_world(request):
    return render(request,'pages/role_of_the_private_sector_in_world.html')

def role_of_the_private_sector_in_development_in_yemen(request):
    return render(request,'pages/role_of_the_private_sector_in_development_in_yemen.html')

def future_of_private_sector_in_Yemen(request):
    return render(request,'pages/future_of_private_sector_in_Yemen.html')

def Government(request):
    return render(request,'pages/E-Government.html')

def implementing_egovernment(request):
    return render(request,'pages/implementing_e-government.html')

def global_experiences_in_egovernment(request):
    return render(request,'pages/global_experiences_in_egovernment.html')

def information_and_communications_technology_in_Yemen(request):
    return render(request,'pages/information_and_communications_technology_in_Yemen.html')

def implementing_egovernment_in_Yemen(request):
    return render(request,'pages/implementing_e-government_in_Yemen.html')

def future_of_eGovernment_Yemen(request):
    return render(request,'pages/future_of_eGovernment_Yemen.html')

def show_publications(request):
    return render(request,'pages/show_publications.html')

def osus_journals(request):
    return render(request,'pages/osus_journals.html')

def view_infograph(request):
    content_type = request.GET.get("type", "all")
    data = []

    if content_type == "all":
        data = list(infographs)

    elif content_type == "economy-and-development":
        for item in infographs:
            if item['category'] == "economy_and_development":
                data.append(item)

    elif content_type == "politics-and-international-relations":
        for item in infographs:
            if item['category'] == "politics_and_international_relations":
                data.append(item)

    elif content_type == "education-and-technology":
        for item in infographs:
            if item['category'] == "education_and_technology":
                data.append(item)

    elif content_type == "society-and-human-development":
        for item in infographs:
            if item['category'] == "society_and_human_development":
                data.append(item)

    elif content_type == "agriculture-and-natural-resources":
        for item in infographs:
            if item['category'] == "agriculture_and_natural_resources":
                data.append(item)

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(data, safe=False)
    
    return render(request, 'pages/infographs.html', {'infographs_json': json.dumps(list(infographs), ensure_ascii=False)})

def infograph_detail(request, slug):
    # بيانات ثابتة للكروت
    data = {
        "The-seven-largest-pharmaceutical-producing-countries-in-2024": {
            'slug': 'The-seven-largest-pharmaceutical-producing-countries-in-2024',
            'title': 'أكثر سبع دول إنتاجًا للأدوية في العام 2024',
            'date': '11 مارس 2025',
            'image': 'imgs/Info-01.png',
        },
        "Top-ten-countries-with-the-largest-uranium-reserves": {
            'slug': 'Top-ten-countries-with-the-largest-uranium-reserves',
            'title': 'أكبر عشر دول في احتياطي اليورانيوم',
            'date': '13 مارس 2025',
            'image': 'imgs/Info-02.png',
        },
        "Government-ministries-and-the-big-five-economies": {
            'slug': 'Government-ministries-and-the-big-five-economies',
            'title': 'الوزارات الحكومية والاقتصادات الخمس الكبرى',
            'date': '15 مارس 2025',
            'image': 'imgs/Info-03.png',
        },
         "Unemployment-in-Arab-countries": {
            'slug': 'Unemployment-in-Arab-countries',
            'title': 'البطالة في الدول العربية',
            'date': '17 مارس 2025',
            'image': 'imgs/Info-04.png',
        },
         "How-education-affects-the-economy": {
            'slug': 'How-education-affects-the-economy',
            'title': 'كيف يؤثر التعليم على الاقتصاد',
            'date': '19 مارس 2025',
            'image': 'imgs/Info-05.png',
        },
        "Private-sector-contribution-to-GDP-2023": {
            'slug': 'Private-sector-contribution-to-GDP-2023',
            'title': 'مساهمة القطاع الخاص في الناتج المحلي الإجمالي 2023',
            'date': '21 مارس 2025',
            'image': 'imgs/Info-06.png',
        },
        "Cotton-kings-2023": {
            'slug': 'Cotton-kings-2023',
            'title': 'ملوك القطن...أكبر عشر دول منتجة للقطن في العالم 2023',
            'date': '23 مارس 2025',
            'image': 'imgs/Info-07.png',
        },
        "Top-10-migrant-exporting-countries-in-2023": {
            'slug': 'Top-10-migrant-exporting-countries-in-2023',
            'title': 'أكثر عشر دول تصديرًا للمهاجرين في 2023',
            'date': '30 أبريل 2025',
            'image': 'imgs/Info-08.png',
        },
        "Taxes-and-companies": {
            'slug': 'Taxes-and-companies',
            'title': 'الضرائب والشركات',
            'date': '25 مارس 2025',
            'image': 'imgs/Info-09.png',
        },
        "higher-education-in-the-Arab-World": {
            'slug': 'higher-education-in-the-Arab-World',
            'title': 'التعليم العالي في العالم العربي',
            'date': '27 مارس 2025',
            'image': 'imgs/Info-10.png',
        },
        "health-care-in-yemen": {
            'slug': 'health-care-in-yemen',
            'title': 'القطاع الصحي في اليمن',
            'date': '29 مارس 2025',
            'image': 'imgs/Info-11.png',
        },
        "the-spread-of-epidemics": {
            'slug': 'the-spread-of-epidemics',
            'title': 'انتشار الأوبئة',
            'date': '3 أبريل 2025',
            'image': 'imgs/Info-12.png',
        },
        "top-ten-Social-care-Systems": {
            'slug': 'top-ten-Social-care-Systems',
            'title': 'أكبر عشر أنظمة رعاية اجتماعية',
            'date': '7 أبريل 2025',
            'image': 'imgs/Info-13.png',
        },
        "largest-healthcare-systems": {
            'slug': 'largest-healthcare-systems',
            'title': 'أكبر أنظمة رعاية صحية',
            'date': '9 أبريل 2025',
            'image': 'imgs/Info-14.png',
        },
        "the-brain-drain-of-the-Arab-world": {
            'slug': 'the-brain-drain-of-the-Arab-world',
            'title': 'هجرة العقول العربية',
            'date': '17 أبريل 2025',
            'image': 'imgs/Info-15.png',
        },
        "the-largest-armies": {
            'slug': 'the-largest-armies',
            'title': 'الجيوش الأكبر',
            'date': '19 أبريل 2025',
            'image': 'imgs/Info-16.png',
        },
        "top-ten-countries-with-the-highest-teacher-density": {
            'slug': 'top-ten-countries-with-the-highest-teacher-density',
            'title': 'أكثر عشر دول في كثافة المعلّمين',
            'date': '20 أبريل 2025',
            'image': 'imgs/Info-17.png',
        },
        "top-ten-countries-with-the-most-doctors": {
            'slug': 'top-ten-countries-with-the-most-doctors',
            'title': 'أكثر عشر دول في كثافة الأطباء',
            'date': '23 أبريل 2025',
            'image': 'imgs/Info-18.png',
        },
        "water-and-Arab-countries": {
            'slug': 'water-and-Arab-countries',
            'title': 'المياه والدول العربية',
            'date': '27 أبريل 2025',
            'image': 'imgs/Info-19.png',
        },
        "The-top-ten-countries-in-remittance-outflows-and-inflows-by-migrants-2024": {
            'slug': 'The-top-ten-countries-in-remittance-outflows-and-inflows-by-migrants-2024',
            'title': 'أكبر عشر دول عربية إصدارًا وتلقيًا لتحويلات المهاجرين 2024',
            'date': '29 أبريل 2025',
            'image': 'imgs/Info-20.png',
        },
        "Countries-that-defeated-thirst-Australia": {
            'slug': 'Countries-that-defeated-thirst-Australia',
            'title': 'دول هزمت العطش - أستراليا',
            'date': '2 يوليو 2025',
            'image': 'imgs/australia.png',
        },
        "Countries-that-defeated-thirst-Jordan": {
            'slug': 'Countries-that-defeated-thirst-Jordan',
            'title': 'دول هزمت العطش - الأردن',
            'date': '7 يوليو 2025',
            'image': 'imgs/jordan.png',
        },
        "Countries-that-defeated-thirst-Morocco": {
            'slug': 'Countries-that-defeated-thirst-Morocco',
            'title': 'دول هزمت العطش - المغرب',
            'date': '11 يوليو 2025',
            'image': 'imgs/morocco.png',
        },
        "Countries-that-defeated-thirst-India": {
            'slug': 'Countries-that-defeated-thirst-India',
            'title': 'دول هزمت العطش - الهند',
            'date': '15 يوليو 2025',
            'image': 'imgs/india.png',
        },
        "Countries-that-defeated-thirst-Singabore": {
            'slug': 'Countries-that-defeated-thirst-Singabore',
            'title': 'دول هزمت العطش - سنغافورة',
            'date': '18 يوليو 2025',
            'image': 'imgs/singabor.png',
        },
        "top-ten-Arab-countries-sending-migrant-remittances-2024": {
            'slug': 'The-top-ten-countries-in-remittance-outflows-and-inflows-by-migrants-2024',
            'title': 'أكبر عشر دول عربية إصدارًا وتلقيًا لتحويلات المهاجرين 2024',
            'date':'29 أبريل 2025',
            'image': 'imgs/Info-20.png',
        },
        "natural-resources-and-economy": {
            'slug': 'natural-resources-and-economy',
            'title': 'هل تعني الثروات الطبيعية اقتصادًا قويًا؟',
            'date': '20 يوليو 2025',
            'image': 'imgs/wealth_one.png',
        },
        "natural-resources-and-fragile-economies": {
            'slug': 'natural-resources-and-fragile-economies',
            'title': 'ثروات طبيعية وفيرة...واقتصادات هشة',
            'date': '22 يوليو 2025',
            'image': 'imgs/wealth_two.png',
        },
        "limited-natural-resources-and-leading-countries": {
            'slug': 'limited-natural-resources-and-leading-countries',
            'title': 'ثروات طبيعية معدودة...ودول في الصدرارة',
            'date': '24 يوليو 2025',
            'image': 'imgs/wealth_three.png',
        },
        "wealth-for-the-benefit-of-the-people": {
            'slug': 'wealth-for-the-benefit-of-the-people',
            'title': 'الثروات لصالح الشعوب',
            'date': '26 يوليو 2025',
            'image': 'imgs/wealth_four.png',
        },
        "natural-resources-alone-are-not-enough": {
            'slug': 'natural-resources-alone-are-not-enough',
            'title': 'الثروات الطبيعية وحدها لا تكفي',
            'date': '27 يوليو 2025',
            'image': 'imgs/wealth_five.png',
        },
        "largest-banks-and-banking-holding-companies-in-2025": {
            'slug': 'largest-banks-and-banking-holding-companies-in-2025',
            'title': 'أكبر البنوك والشركات المصرفية القابضة في العالم 2025',
            'date': '3 أغسطس 2025',
            'image': 'imgs/bank.png',
        },
        "worlds-most-valuable-companies-2025": {
            'slug': 'worlds-most-valuable-companies-2025',
            'title': 'الشركات الأكثر قيمة في العالم 2025',
            'date': '3 أغسطس 2025',
            'image': 'imgs/company.png',
        },
        "largest-companies-in-the-world-by-number-of-employees": {
            'slug': 'largest-companies-in-the-world-by-number-of-employees',
            'title': 'أكبر الشركات في العالم من حيث عدد العاملين',
            'date': '3 أغسطس 2025',
            'image': 'imgs/employees.png',
        },
        "Canada-the-programmatic-review-that-extinguished-the-deficit": {
            'slug': 'Canada-the-programmatic-review-that-extinguished-the-deficit',
            'title': 'كندا 1494-1498...المراجعة البرنامجية التي أطفأت العجز',
            'date': '13 أغسطس 2025',
            'image': 'imgs/canada.png',
        },
        "Government-reform-in-Japan": {
            'slug': 'Government-reform-in-Japan',
            'title': 'الإصلاح الحكومي في اليابان',
            'date': '10 أغسطس 2025',
            'image': 'imgs/japan.png',
        },
        "NewZealand-from-deficit-to-surplus": {
            'slug': 'NewZealand-from-deficit-to-surplus',
            'title': 'نيوزيلندا من العجز إلى الفائض',
            'date': '16 أغسطس 2025',
            'image': 'imgs/newzealand.png',
        },
        "Netherlands-from-hunger-winter-to-high-tech-agriculture": {
            'slug': 'Netherlands-from-hunger-winter-to-high-tech-agriculture',
            'title': 'هولندا...من شتاء الجوع إلى الزارعة عالية التقنية',
            'date': '22 أغسطس 2025',
            'image': 'imgs/netherland.jpg',
        },
        "United-Kingdom-Civil-Service-Reform-1979-1997": {
            'slug': 'United-Kingdom-Civil-Service-Reform-1979-1997',
            'title': 'الممكلة المتحدة...إصلاح الخدمة المدنية 1979 - 1997',
            'date': '20 أغسطس 2025',
            'image': 'imgs/united kingdom.jpg',
        },
        "The_Most_Important_Job_Skills_In_2025": {
            'slug': 'The_Most_Important_Job_Skills_In_2025',
            'title': 'أهم المهارات الوظيفية في 2025',
            'date': '25 أغسطس 2025',
            'image': 'imgs/thinking.jpg',
        },
        "economic_investment_in_education": {
            'slug': 'economic_investment_in_education',
            'title': 'الاستثمار الاقتصادي في التعليم',
            'date': '27 أغسطس 2025',
            'image': 'imgs/economic_investment_in_education.jpg',
        },
        "most_valuable_industries_in_2025": {
            'slug': 'most_valuable_industries_in_2025',
            'title': 'الصناعات الأكثر قيمة في 2025',
            'date': '29 أغسطس 2025',
            'image': 'imgs/most_valuable_industries.jpg',
        },
        "migration_between_east_and_west": {
            'slug': 'migration_between_east_and_west',
            'title': 'الهجرة بين الشرق والغرب',
            'description': 'أرقام, اتجاهات, وتحديات',
            'date': '5 سبتمبر 2025',
            'image': 'imgs/migration_between_east_and_west.jpg',
        },
        "the_best_education_systems_around_the_world": {
            'slug': 'the_best_education_systems_around_the_world',
            'title': 'أفضل أنظمة التعليم حول العالم',
            'date': '13 سبتمبر 2025',
            'image': 'imgs/best_education_systems.jpg',
        },
        "japan_from_destruction_to_leadership": {
            'slug': 'japan_from_destruction_to_leadership',
            'title': 'اليابان من الدمار إلى الريادة',
            'date': '15 سبتمبر 2025',
            'image': 'imgs/japan_from_destruction_to_leadership.jpg',
        },
        "Morocco_leads_the_way": {
            'slug': 'Morocco_leads_the_way',
            'title': 'المغرب يقود الطريق',
            'description': 'قصة صناعة السيارات في المغرب',
            'date': '20 سبتمبر 2025',
            'image': 'imgs/Morocco_leads_the_way.jpg',
        },
        "Malaysia_from_an_agricultural_country_to_an_economic_tiger": {
            'slug': 'Malaysia_from_an_agricultural_country_to_an_economic_tiger',
            'title': 'ماليزيا من دولة زراعية إلى نمر اقتصادي ',
            'date': '20 سبتمبر 2025',
            'image': 'imgs/Malaysia_from_an_agricultural_country_to_an_economic.jpg',
        },
        "Largest_tourism_economies": {
            'slug': 'Largest_tourism_economies',
            'title': 'أكبر الاقتصادات السياحة في العالم 2024',
            'date': '3 نوفمبر 2025',
            'image': 'imgs/Tourism-Economies-I.jpg',
        },
        "Best_countries_in_terms_of_quality_of_life": {
            'slug': 'Best_countries_in_terms_of_quality_of_life',
            'title': 'أفضل الدول من حيث جودة الحياة',
            'date': '5 نوفمبر 2025',
            'image': 'imgs/best_countries_in_quality_of_life.jpg',
        },
        "Major_economies_reliance_on_exports": {
            'slug': 'Major_economies_reliance_on_exports',
            'title': 'اعتماد الاقتصادات الكبرى على التصدير',
            'date': '7 نوفمبر 2025',
            'image': 'imgs/major_economies_reliance_on_exports.jpg',
        },
        "Major_economies_reliance_on_imports": {
            'slug': 'Major_economies_reliance_on_imports',
            'title': 'اعتماد الاقتصادات الكبرى على الواردات',
            'date': '9 نوفمبر 2025',
            'image': 'imgs/major_economies_reliance_on_imports.jpg',
        },
        "Denmarks_shift_from_an_oil_crisis_to_a_wind_economy": {
            'slug': 'Denmarks_shift_from_an_oil_crisis_to_a_wind_economy',
            'title': 'التحول الدنماركي من أزمة النفط إلى اقتصاد الرياح',
            'date': '11 نوفمبر 2025',
            'image': 'imgs/danish_transformation.png',
        },
        "The_most_innovative_countries_in_the_world_in_2025": {
            'slug': 'The_most_innovative_countries_in_the_world_in_2025',
            'title': 'أكثر دول العالم ابتكارًا في 2025',
            'date': '13 نوفمبر 2025',
            'image': 'imgs/the_most_innovative_countries_in_the_world_in_2025.jpg',
        },
        "Number_of_immigrants_in_Europea_countries_2024": {
            'slug': 'Number_of_immigrants_in_Europea_countries_2024',
            'title': 'أعداد المهاجرين في الدول الأوروبية 2024',
            'date': '15 نوفمبر 2025',
            'image': 'imgs/number_of_immigrants_in_Europea_countries_2024.jpg',
        },
        "Largest_workforce_by_country_in_2024": {
            'slug': 'Largest_workforce_by_country_in_2024',
            'title': 'أكبر القوى العاملة حسب الدول في 2024',
            'date': '17 نوفمبر 2025',
            'image': 'imgs/largest_workforce_by_country_in_2024.jpg',
        },
        "Gross_domestic_product_2024": {
            'slug': 'Gross_domestic_product_2024',
            'title': 'في هذه الدول، تسهم الثروات الطبيعية بأقل من 1% من الناتج المحلي.. فكم يبلغ حجم ناتج كل منها وما مرتبتها عالميًا؟',
            'date': '1 ديسمبر 2025',
            'image': 'imgs/gross_domestic_product.png',
        },
        "GDP_per_capita": {
            'slug': 'GDP_per_capita',
            'title': 'في هذه الدول، لا تتجاوز مساهمة الثروات الطبيعية 1% من الناتج المحلي الإجمالي، ومع ذلك تمتلك اقتصادات كبرى عالميًا. تعرّف على الناتج المحلي الإجمالي للفرد فيها.',
            'date': '5 ديسمبر 2025',
            'image': 'imgs/gdp_per_capita.png',
        },
        "GDP_per_capita_income": {
            'slug': 'GDP_per_capita_income',
            'title': 'رغم محدودية الثروات الطبيعية، تُعد هذه الدول من أقوى اقتصادات العالم، ويُعرض فيها نصيب الفرد من الدخل القومي.',
            'date': '7 ديسمبر 2025',
            'image': 'imgs/gdp_per_capita_income.jpg',
        },
        "GDP_government_effectiveness": {
            'slug': 'GDP_government_effectiveness',
            'title': 'رغم أن مساهمة الثروات الطبيعية في هذه الدول أقل من 1% من اقتصادها، إلا أنها تتصدر مؤشرات فعالية الحكومة عالميًا.',
            'date': '9 ديسمبر 2025',
            'image': 'imgs/gdp_government_effectiveness.png',
        },
        "GDP_workforce": {
            'slug': 'GDP_workforce',
            'title': 'رغم محدودية مساهمة الثروات الطبيعية في اقتصادات هذه الدول، إلا أنها تمتلك قوى عاملة نشطة ومعدلات مشاركة مرتفعة في سوق العمل.',
            'date': '11 ديسمبر 2025',
            'image': 'imgs/gdp_workforce.png',
        },
        "GDP_Unemployment_Rate": {
            'slug': 'GDP_Unemployment_Rate',
            'title': 'رغم أن مساهمة الثروات الطبيعية في اقتصادات هذه الدول أقل من 1% من الناتج المحلي الإجمالي، إلا أن معدلات البطالة فيها تبقى منخفضة نسبيًا.',
            'date': '13 ديسمبر 2025',
            'image': 'imgs/gdp_unemployment_rate.png',
        },
        "GDP_healthcare_services": {
            'slug': 'GDP_healthcare_services',
            'title': 'رغم أن مساهمة الثروات الطبيعية في هذه الدول لا تتجاوز 1% من الناتج المحلي الإجمالي، إلا أنها حققت مستويات مرتفعة من تغطية خدمات الرعاية الصحية الأساسية.',
            'date': '15 ديسمبر 2025',
            'image': 'imgs/gdp_healthcare_services.png',
        },
        "GDP_homicides": {
            'slug': 'GDP_homicides',
            'title': 'رغم أن مساهمة الثروات الطبيعية في اقتصادات هذه الدول لا تتجاوز 1% من الناتج المحلي الإجمالي، إلا أن معدلات الجريمة والقتل العمد فيها تبقى من بين الأدنى عالميًا.',
            'date': '17 ديسمبر 2025',
            'image': 'imgs/gdp_homicides.png',
        },
        "Global_perspective_on_environmental_performance_2024": {
            'slug': 'Global_perspective_on_environmental_performance_2024',
            'title': 'منظور عالمي للأداء البيئي 2024.. الدول الأفضل أداءً',
            'date': '19 ديسمبر 2025',
            'image': 'imgs/global_perspective_on_environmental_performance_2024.jpg',
        },
        "Performance_in_the_2024_Cybersecurity_Index": {
            'slug': 'Performance_in_the_2024_Cybersecurity_Index',
            'title': 'تقييم أداء الدول في مؤشر الأمن السيبراني لعام 2024',
            'date': '21 ديسمبر 2025',
            'image': 'imgs/performance_in_the_2024_Cybersecurity_Index.jpg',
        },
        "Global_Knowledge_Index": {
            'slug': 'Global_Knowledge_Index',
            'title': 'أفضل عشر دول عالميًا في مؤشر المعرفة العالمي لعام 2025',
            'date': '7 يناير 2026',
            'image': 'imgs/global_knowledge_index.jpg',
        },
        "GDP_growth_rates_in_2025": {
            'slug': 'GDP_growth_rates_in_2025',
            'title': 'أعلى 10 دول في العالم من حيث معدلات النمو الحقيقي المتوقع للناتج المحلي الإجمالي في عام 2025',
            'date': '10 يناير 2026',
            'image': 'imgs/gdp_growth_rates_in_2025.jpg',
        },
        "Top_10_countries_health_spending": {
            'slug': 'Top_10_countries_health_spending',
            'title': 'أفضل 10 دول من حيث الإنفاق الصحي العام الحكومي المحلي',
            'date': '14 يناير 2026',
            'image': 'imgs/top_10_countries_health_spending.jpg',
        },
        "Top_10_countries_in_terms_of_government_spending_on_local_health": {
            'slug': 'Top_10_countries_in_terms_of_government_spending_on_local_health',
            'title': 'أفضل 10 دول من حيث الإنفاق الحكومي العام المحلي على الصحة',
            'date': '17 يناير 2026',
            'image': 'imgs/top_10_countries_in_terms_of_government_spending_on_local_health.jpg',
        },
        "Comparison_between_countries_in_development_and_administrative_reform": {
            'slug': 'Comparison_between_countries_in_development_and_administrative_reform',
            'title': 'مقارنة بين الدول في التنمية والإصلاح الإداري، بين الواقع والمفترض',
            'date': '24 يناير 2026',
            'image': 'imgs/development_and_administrative_reform.jpeg',
        },
        "Reinventing_Government_by_David_Osborne_and_Ted": {
            'slug': 'Reinventing_Government_by_David_Osborne_and_Ted',
            'title': 'إعادة اختراع الحكومة ديفيد أوزبورن & تيد غايبلر (1991-1992)',
            'date': '28 يناير 2026',
            'image': 'imgs/reinventing_government_by_David_and_Ted.jpeg',
        },
        "The_top_10_leading_countries_in_economic_balance_in_the_world_for_2025": {
            'slug': 'The_top_10_leading_countries_in_economic_balance_in_the_world_for_2025',
            'title': 'أفضل 10 دول رائدة في التوازن الاقتصادي في العالم لعام 2025',
            'date': '2 فبراير 2026',
            'image': 'imgs/the_top 10_leading_countries_in_economic.jpeg',
        },
        "Top_10_countries_in_the_global_trade_transformation": {
            'slug': 'Top_10_countries_in_the_global_trade_transformation',
            'title': 'أفضل 10 دول في تحولات التجارة العالمية نحو الاستدامة (اقتصاديًا واجتماعيًّا وبيئيًا) في ظل التحديات الجيوسياسية لعام 2025',
            'date': '7 فبراير 2026',
            'image': 'imgs/top_10_countries_in_the_global_trade_transformation.jpeg',
        },
        "Top_10_Leading_Countries_in_Electronic_Payments_Globally_for_2025": {
            'slug': 'Top_10_Leading_Countries_in_Electronic_Payments_Globally_for_2025',
            'title': 'أفضل 10 دول رائدة في الدفع الإلكتروني عالميًا لعام 2025',
            'date': '15 فبراير 2026',
            'image': 'imgs/top_10_leading_countries_in_electronic_payments.jpeg',
        },
        "Predictions_for_the_10_countries_with_the_largest_deficits": {
            'slug': 'Predictions_for_the_10_countries_with_the_largest_deficits',
            'title': 'توقعات أكبر 10 دول عجزًا في الموازنة من الناتج المحلي الإجمالي لعام 2025',
            'date': '28 فبراير 2026',
            'image': 'imgs/budget_deficit.jpeg',
        },
        "The_10_most_expensive_European_countries_for_gasoline_prices_at_the_beginning_of_2026": {
            'slug': 'The_10_most_expensive_European_countries_for_gasoline_prices_at_the_beginning_of_2026',
            'title': 'أغلى 10 دول أوروبية في أسعار البنزين بمطلع عام 2026',
            'date': '1 مارس 2026',
            'image': 'imgs/the_10_most_expensive_european_countries_for_gasoline_prices.jpeg',
        },
        "The_best_education_systems_2025": {
            'slug': 'The_best_education_systems_2025',
            'title': 'أفضل أنظمة التعليم التي صنعت نهضة الدول 2025م',
            'date': '30 مارس 2026',
            'image': 'imgs/the_best_education_systems.jpeg',
        },
        "Leading_countries_in_the_Digital_Government_Index_2025": {
            'slug': 'Leading_countries_in_the_Digital_Government_Index_2025',
            'title': 'الدول الرائدة في مؤشر الحكومة الرقمية 2025م',
            'date': '31 مارس 2026',
            'image': 'imgs/leading_countries_in_the_digital_government_index_2025.jpeg',
        },
        "Leading_countries_in_the_Global_Investment_Risk_and_Resilience_Index": {
            'slug': 'Leading_countries_in_the_Global_Investment_Risk_and_Resilience_Index',
            'title': 'الدول الرائدة في مؤشر مخاطر الاستثمار والمرونة العالمية',
            'date': '7 أبريل 2026',
            'image': 'imgs/leading_countries_in_the_global_investment_risk.jpeg',
        },
        "Comparison_between_the_worlds_most_powerful_political_systems": {
            'slug': 'Comparison_between_the_worlds_most_powerful_political_systems',
            'title': 'مقارنة بين أقوى النظم السياسية عالميًا',
            'date': '13 أبريل 2026',
            'image': 'imgs/comparison_between_the_worlds_most_powerful_political_systems.jpeg',
        },
        "Leading_countries_in_the_economic_contribution_of_family_businesses": {
            'slug': 'Leading_countries_in_the_economic_contribution_of_family_businesses',
            'title': 'ريادة الدول في إسهام الشركات العائلية اقتصاديًا',
            'date': '15 أبريل 2026',
            'image': 'imgs/leading_countries_in_the_economic_contribution_of_family_businesses.jpeg',
        },
        "Reducing_state_costs_and_transferring_the_burden_of_employment_to_the_private_sector": {
            'slug': 'Reducing_state_costs_and_transferring_the_burden_of_employment_to_the_private_sector',
            'title': 'خفض كلفة الدولة ونقل عبء التوظيف إلى القطاع الخاص',
            'date': '20 أبريل 2026',
            'image': 'imgs/reducing_state_costs_and_transferring.jpeg',
        },
        "The_worlds_best_private_sector_economies_2025": {
            'slug': 'The_worlds_best_private_sector_economies_2025',
            'title': 'أفضل اقتصادات القطاع الخاص في العالم 2025',
            'date': '6 مايو 2026',
            'image': 'imgs/the_world_best_private_sector_economies_2025.jpeg',
        },
        "Why_is_education_in_Finland_the_best_in_the_world": {
            'slug': 'Why_is_education_in_Finland_the_best_in_the_world',
            'title': 'لماذا يُعد التعليم في فنلندا الأفضل في العالم؟',
            'date': '11 مايو 2026',
            'image': 'imgs/why_is_education_in_finland_the_best_in_the_world.jpeg',
        },
        "state_building_how_do_countries_succeed_and_why_do_others_fail": {
            'slug': 'state_building_how_do_countries_succeed_and_why_do_others_fail',
            'title': 'بناء الدولة كيف تنجح الدول .. ولماذا تفشل أخرى؟',
            'date': '20 مايو 2026',
            'image': 'imgs/state_building.jpeg',
        },
        "The_road_to_slavery": {
            'slug': 'The_road_to_slavery',
            'title': 'الطريق إلى الرِّق',
            'date': '6 يونيو 2026',
            'image': 'imgs/the_road_to_slavery.jpeg',
        },
        "How_did_Singapore_build_a_government": {
            'slug': 'How_did_Singapore_build_a_government',
            'title': 'كيف بنت سنغافورة حكومة فعّالة',
            'date': '8 يونيو 2026',
            'image': 'imgs/how_did_singapore_build_a_government.jpg',
        },
        "Governance_and_good_governance": {
            'slug': 'Governance_and_good_governance',
            'title': 'الحوكمة والحوكمة الرشيدة',
            'date': '23 يونيو 2026',
            'image': 'imgs/governance_and_good_governance.jpg',
        },
        "Why_do_nations_fail": {
            'slug': 'Why_do_nations_fail',
            'title': 'لماذا تفشل الأمم؟',
            'date': '27 يونيو 2026',
            'image': 'imgs/why_do_nations_fail.jpg',
        },
        "The_Impossible_State": {
            'slug': 'The_Impossible_State',
            'title': 'الدولة المستحيلة',
            'date': '1 يوليو 2026',
            'image': 'imgs/the_impossible_state.jpeg',
        },
        "Why_do_Scandinavian_countries_top_global_happiness_indices": {
            'slug': 'Why_do_Scandinavian_countries_top_global_happiness_indices',
            'title': 'لماذا تتصدر الدول الإسكندنافية  مؤشرات السعادة العالمية؟',
            'date': '4 يوليو 2026',
            'image': 'imgs/why_do_scandinavian_countries_top_global_happiness_indices.jpeg',
        },
        "rich_country_and_poor_country": {
            'slug': 'rich_country_and_poor_country',
            'title': 'ملخص كتاب الدولة الغنية والدولة الفقيرة',
            'date': '6 يوليو 2026',
            'image': 'imgs/rich_country_and_poor_country.jpeg',
        },
        "reasons_for_Rwanda_success_after_war": {
            'slug': 'reasons_for_Rwanda_success_after_war',
            'title': 'أسباب نجاح رواندا بعد الحرب',
            'date': '12 يوليو 2026',
            'image': 'imgs/reasons_for_Rwanda_success_after_war.jpeg',
        },
        "Productive_economy_or_rentier_economy": {
            'slug': 'Productive_economy_or_rentier_economy',
            'title': 'الاقتصاد المنتج أم الاقتصاد الريعي؟',
            'date': '13 يوليو 2026',
            'image': 'imgs/productive_economy_or_rentier_conomy.jpeg',
        },
        "Why_do_developed_countries_rely_on_private_sector": {
            'slug': 'Why_do_developed_countries_rely_on_private_sector',
            'title': 'لماذا تعتمد الدول المتقدمة على القطاع الخاص؟',
            'date': '14 يوليو 2026',
            'image': 'imgs/Why_do_developed_countries_rely_on_private_sector.jpeg',
        },
        "Why_do_countries_compete_to_attract_investor": {
            'slug': 'Why_do_countries_compete_to_attract_investor',
            'title': 'لماذا تتنافس الدول على جذب المستثمرين؟',
            'date': '19 يوليو 2026',
            'image': 'imgs/why_do_countries_compete_to_attract_investor.jpeg',
        },
        "The_Japanese_experience_in_human_development": {
            'slug': 'The_Japanese_experience_in_human_development',
            'title': 'التجربة اليابانية في بناء الإنسان',
            'date': '25 يوليو 2026',
            'image': 'imgs/the_Japanese_experience_in_human_development.jpeg',
        },
        "Impact_of_infrastructure_on_investment": {
            'slug': 'Impact_of_infrastructure_on_investment',
            'title': 'أثر البنية التحتية على الاستثمار',
            'date': '27 يوليو 2026',    
            'image': 'imgs/impact_of_infrastructure_on_investment.jpeg',
        },
        "South_Koreas_Development_Experience": {
            'slug': 'South_Koreas_Development_Experience',
            'title': 'تجربة كوريا الجنوبية في التنمية',
            'date': '29 يوليو 2026',
            'image': 'imgs/south_koreas_development_experience.jpeg',
        },
        "Key_business_environment_indicators": {
            'slug': 'Key_business_environment_indicators',
            'title': 'أهم مؤشرات بيئة الأعمال',
            'date': '1 أغسطس 2026',
            'image': 'imgs/key_business_environment_indicators.jpeg',
        },
        "Education_in_Norway": {
            'slug': 'Education_in_Norway',
            'title': 'التعليم في النرويج',
            'date': '13 أغسطس 2026',
            'image': 'imgs/education_in_norway.jpeg',
        },
        "Swedish_healthcare_system": {
            'slug': 'Swedish_healthcare_system',
            'title': 'النظام الصحي في السويد',
            'date': '14 أغسطس 2026',
            'image': 'imgs/swedish_healthcare_system.jpeg',
        },
        "Political_Economy_of_Food_Sovereignty_in_Arab_Countries": {
            'slug': 'Political_Economy_of_Food_Sovereignty_in_Arab_Countries',
            'title': 'ملخص كتاب الاقتصاد السياسي للسيادة الغذائية في الدول العربية',
            'date': '15 أغسطس 2026',
            'image': 'imgs/political_economy_of_food_sovereignty_in_arab_countries.jpeg',
        },
        "How_did_Chinas_industrial_revolution_begin": {
            'slug': 'How_did_Chinas_industrial_revolution_begin',
            'title': 'كيف بدأت النهضة الصناعية الصينية؟',
            'date': '22 أغسطس 2026',
            'image': 'imgs/how_did_Chinas_industrial_revolution_begin.jpeg',
        },
        "Swiss_healthcare_system": {
            'slug': 'Swiss_healthcare_system',
            'title': 'النظام الصحي في سويسرا',
            'date': '29 أغسطس 2026',
            'image': 'imgs/swiss_healthcare_system.jpeg',
        },
        "Masters_of_Poverty_Book": {
            'slug': 'Masters_of_Poverty_Book',
            'title': 'مراجعة أكاديمية لكتاب سادة الفقر',
            'date': '30 أغسطس 2026',
            'image': 'imgs/masters_of_poverty_book.jpeg',
        },
        "Largest_employers": {
            'slug': 'Largest_employers',
            'title': 'أكبر الشركات توظيفًا للعمالة',
            'date': '31 أغسطس 2026',
            'image': 'imgs/largest_employers.jpeg',
        },
        "How_did_human_development_evolve_in_Rwanda": {
            'slug': 'How_did_human_development_evolve_in_Rwanda',
            'title': 'كيف تحولت التنمية البشرية في رواندا؟',
            'date': '2 سبتمبر 2026',
            'image': 'imgs/how_did_human_development_evolve_in_rwanda.jpeg',
        },
        "Top_10_Countries_on_the_Quality_of_Life_Index": {
            'slug': 'Top_10_Countries_on_the_Quality_of_Life_Index',
            'title': 'أفضل 10 دول في مؤشر معايير جودة الحياة',
            'date': '7 سبتمبر 2026',
            'image': 'imgs/top_10_countries_on_the_quality_of_life_index.jpeg',
        },
        "Countries_transition_from_selling_raw_materials_to_manufacturing": {
            'slug': 'Countries_transition_from_selling_raw_materials_to_manufacturing',
            'title': 'كيف تنتقل الدول من بيع المواد الخام إلى صناعة المنتجات؟',
            'date': '13 سبتمبر 2026',
            'image': 'imgs/countries_transition_from_selling_raw_materials_to_manufacturing.jpeg',
        },
        "Education_in_China": {
            'slug': 'Education_in_China',
            'title': 'التعليم في الصين',
            'date': '14 سبتمبر 2026',
            'image': 'imgs/education_in_china.jpeg',
        },
        "Education_in_Japan": {
            'slug': 'Education_in_Japan',
            'title': 'التعليم في اليابان',
            'date': '19 سبتمبر 2026',
            'image': 'imgs/education_in_japan.jpeg',
        },
        "How_is_New_Zealands_smallholder_turning_into_a_global_export_power": {
            'slug': 'How_is_New_Zealands_smallholder_turning_into_a_global_export_power',
            'title': 'كيف حوّلت نيوزيلندا المزارع الصغيرة إلى قوة تصديرية عالمية؟',
            'date': '23 سبتمبر 2026',
            'image': 'imgs/how_is_new_zealands_smallholder.jpg',
        },
        "Competition_between_the_Indian_environment": {
            'slug': 'Competition_between_the_Indian_environment',
            'title': 'التنافس على المحيط الهندي وصناعة نظام عالمي جديد',
            'date': '30 سبتمبر 2026',
            'image': 'imgs/competition_on_the_indian_environment.jpeg',
        },
        "How_did_Singapore_build_one_of_the_most_successful_education_systems": {
            'slug': 'How_did_Singapore_build_one_of_the_most_successful_education_systems',
            'title': 'كيف صنعت سنغافورة أحد أكثر الأنظمة التعليمية نجاحًا في العالم؟',
            'date': '4 أكتوبر 2026',
            'image': 'imgs/how_did_Singapore_build_one_of_the_most_successful_education_systems.jpeg',
        },
        "Comparison_of_the_Top_10_Countries_in_Agriculture_Food_Security_and_Agricultural_Trade": {
            'slug': 'Comparison_of_the_Top_10_Countries_in_Agriculture_Food_Security_and_Agricultural_Trade',
            'title': 'مقارنة أبرز 10 دول في الزراعة والأمن الغذائي والتجارة الزراعية',
            'date': '6 أكتوبر 2026',
            'image': 'imgs/comparison_of_the_top_10_countries_in_agriculture_food_security.jpeg',
        },
        "Countries_with_the_highest_and_lowest_percentages_of_citizens_living_abroad": {
            'slug': 'Countries_with_the_highest_and_lowest_percentages_of_citizens_living_abroad',
            'title': 'أعلى وأدنى الدول في نسبة مواطنيها بالخارج',
            'date': '12 أكتوبر 2026',
            'image': 'imgs/countries_with_the_highest_and_lowest_percentages_of_citizens_living_abroad.jpeg',
        },
        "How_did_South_Korea_turn_waste_into_energy": {
            'slug': 'How_did_South_Korea_turn_waste_into_energy',
            'title': 'كيف حولت كوريا الجنوبية النفايات إلى طاقة؟',
            'date': '13 أكتوبر 2026',
            'image': 'imgs/how_did_south_korea_turn_waste_into_energy.jpeg',
        },
        "Developmental_State": {
            'slug': 'Developmental_State',
            'title': 'الدولة التنموية',
            'date': '17 أكتوبر 2026',
            'image': 'imgs/developmental_state.webp',
        },
        "Countries_Most_Attractive_to_Foreign_Investment": {
            'slug': 'Countries_Most_Attractive_to_Foreign_Investment',
            'title': 'أكثر الدول جذبًا للاستثمار الأجنبي',
            'date': '19 أكتوبر 2026',
            'image': 'imgs/countries_most_attractive_to_foreign_investment.webp',
        },
        "Government_effectiveness_index_for_iceland": {
            'slug': 'Government_effectiveness_index_for_iceland',
            'title': 'مؤشر فعالية الحكومة في آيسلندا',
            'date': '27 أكتوبر 2026',
            'image': 'imgs/government_effectiveness_index_for_iceland.webp',
        },
        "Where_does_the_economic_power_of_the_United_States_come_from": {
            'slug': 'Where_does_the_economic_power_of_the_United_States_come_from',
            'title': 'من أين تأتي قوة الولايات المتحدة الاقتصادية؟',
            'date': '31 أكتوبر 2026',
            'image': 'imgs/where_does_the_economic_power_of_the_United_States_come_from.webp',
        },
        "Top_10_countries_in_the_Rule_of_Law_Index": {
            'slug': 'Top_10_countries_in_the_Rule_of_Law_Index',
            'title': 'أفضل 10 دول في مؤشر سيادة القانون',
            'date': '7 نوفمبر 2026',
            'image': 'imgs/top_10_countries_in_the_rule_of_law_index.webp',
        },
        "Who_possesses_wealth": {
            'slug': 'Who_possesses_wealth',
            'title': 'من يملك الثروة؟ الأرض أم الإنسان؟',
            'date': '9 نوفمبر 2026',
            'image': 'imgs/who_possesses_wealth.webp',
        },
        "Regulatory_Quality_Index_in_Singapore": {
            'slug': 'Regulatory_Quality_Index_in_Singapore',
            'title': 'مؤشر الجودة التنظيمية في سنغافورة',
            'date': '14 نوفمبر 2026',
            'image': 'imgs/regulatory_quality_index_in_singapore.webp',
        },
        "From_an_Bloated_State_to_a_Lean_State": {
            'slug': 'From_an_Bloated_State_to_a_Lean_State',
            'title': 'من الدولة المتضخمة إلى الدولة الرشيقة... هل كثرة الجهاز الإداري تعني دولة أقوى؟',
            'date': '16 نوفمبر 2026',
            'image': 'imgs/from_an_bloated_state_to_a_Lean_state.webp',
        },
        "Human_Development_Index_in_Denmark": {
            'slug': 'Human_Development_Index_in_Denmark',
            'title': 'مؤشر التنمية البشرية في الدنمارك',
            'date': '17 نوفمبر 2026',
            'image': 'imgs/human_development_index_in_denmark.webp',
        },
        "How_has_Germany_enhanced_the_quality_of_economic_opportunities": {
            'slug': 'How_has_Germany_enhanced_the_quality_of_economic_opportunities',
            'title': 'كيف عززت ألمانيا جودة الفرص الاقتصادية؟',
            'date': '28 نوفمبر 2026',
            'image': 'imgs/how_has_germany_enhanced_the_quality_of_economic_opportunities.webp',
        },
        "Government_Effectiveness_Index_in_Switzerland": {
            'slug': 'Government_Effectiveness_Index_in_Switzerland',
            'title': 'مؤشر فعالية الحكومة في سويسرا',
            'date': '29 نوفمبر 2026',
            'image': 'imgs/government_effectiveness_index_in_switzerland.webp',
        },
        "Political_Stability_Index_in_Finland": {
            'slug': 'Political_Stability_Index_in_Finland',
            'title': 'مؤشر الاستقرار السياسي في فنلندا',
            'date': '1 ديسمبر 2026',
            'image': 'imgs/political_stability_index_in_finland.webp',
        },
        "Networked_Readiness_Index_in_the_Netherlands": {
            'slug': 'Networked_Readiness_Index_in_the_Netherlands',
            'title': 'مؤشر الجاهزية الشبكية (الرقمية) في هولندا',
            'date': '7 ديسمبر 2026',
            'image': 'imgs/networked_readiness_index_in_the_netherlands.webp',
        },
        "From_the_Bureaucratic_State_to_the_Agile_State": {
            'slug': 'From_the_Bureaucratic_State_to_the_Agile_State',
            'title': 'من الدولة البيروقراطية إلى الدولة الرشيقة، كيف تصنع الحكومة الكفؤة اقتصادًا منتجًا؟',
            'date': '8 ديسمبر 2026',
            'image': 'imgs/from_the_bureaucratic_state_to_the_agile_state.webp',
        },
        "How_has_technology_become_a_driver_of_economic_growth": {
            'slug': 'How_has_technology_become_a_driver_of_economic_growth',
            'title': 'كيف أصبحت التكنولوجيا محركًا للنمو الاقتصادي؟',
            'date': '12 ديسمبر 2026',
            'image': 'imgs/how_has_technology_become_a_driver_of_economic_growth.webp',
        },
        "The_10_Best_Countries_for_Work_Life_Balance_in_2025": {
            'slug': 'The_10_Best_Countries_for_Work_Life_Balance_in_2025',
            'title': 'أفضل 10 دول لتحقيق التوازن بين العمل والحياة في 2025م',
            'date': '13 ديسمبر 2026',
            'image': 'imgs/the_10_best_countries_for_work_life_balance_in_2025.webp',
        },
        "The_Economics_of_Poverty_and_Income_Distribution": {
            'slug': 'The_Economics_of_Poverty_and_Income_Distribution',
            'title': 'اقتصاد الفقر وتوزيع الدخل',
            'date': '22 ديسمبر 2026',
            'image': 'imgs/the_economics_of_poverty_and_income_distribution.webp',
        },
        "Summary_of_the_Institutions_Book": {
            'slug': 'Summary_of_the_Institutions_Book',
            'title': 'خلاصة كتاب: المؤسسات (Institutions)',
            'date': '23 ديسمبر 2026',
            'image': 'imgs/summary_of_the_institutions_book.webp',
        },
    } 

    detail = data.get(slug)
    if not detail:
        # يمكنك هنا إعادة توجيه إلى صفحة 404 أو عرض رسالة
        return render(request, 'pages/404.html')

    return render(request, 'pages/infograph_detail.html', {'detail': detail, 'infographs': list(data.values())})

    
def error_404(request,exception):
    return render(request,'pages/404_error.html', status=404)


def journal_studies(request):
    context = None
    issue_one = [
        {'subject': 'اقتصاد السوق الاجتماعي', 'url': 'SocialMarketEconomy', 'image': 'imgs/Journal-01-index.jpg', 'date': '20 مارس  2025'},
        {'subject': 'النهضة الزراعية في اليمن', 'url': 'AgriculturalRenaissanceInYemen', 'image': 'imgs/Journal-02-index.jpg', 'date': '20 مارس  2025'},
        {'subject': 'النظام التعليمي في اليمن', 'url': 'EducationalSystemInYemen', 'image': 'imgs/Journal-03-index.jpg', 'date': '20 مارس  2025'},
        {'subject': 'القضاء في اليمن', 'url': 'JudiciaryInYemen', 'image': 'imgs/Journal-04-index.jpg', 'date': '20 مارس  2025'},
        {'subject':'الوظائف في اليمن', 'url': 'JobsInYemen', 'image': 'imgs/Journal-05-index.jpg', 'date': '20 مارس  2025'},
        {'subject': 'النظافة وإدارة النفايات الصلبة', 'url': 'HygieneAndSolidWasteManagement', 'image': 'imgs/Journal-06-index.jpg', 'date': '20 مارس  2025'},
    ]

    issue_two = [
        {'subject': 'ظاهرة التسول في اليمن', 'url': 'BeggingPhenomenonInYemen', 'image': 'imgs/Journal-7-index.jpg', 'date': '15 يونيو  2025'},
        {'subject': 'الإدارة المحلية في اليمن', 'url': 'LocalGovernanceInYemen', 'image': 'imgs/Journal-8.png', 'date': '15 يونيو  2025'},   
        {'subject': 'فاعلية المنظومة العدلية والرقابية في اليمن', 'url': 'EffectivenessOfTheJudicialAndOversightSystemInYemen', 'image': 'imgs/Journal-9-index.jpg', 'date': '15 يونيو  2025'},
        {'subject': 'التأمين الصحي الاجتماعي في اليمن', 'url': 'SocialHealthInsuranceInYemen', 'image': 'imgs/Journal-10-index.jpg', 'date': '15 يونيو  2025'},   
    ]

    issue_three = [
        {'subject': 'أثر الازدواج الوظيفي للقيادة الإدارية على جودة اتخاذ القرار والعمل المؤسسي', 'url': 'DualFunctionalForAdministrative', 'image': 'imgs/Journal-11-index.jpg', 'date': '25 سبتمبر 2025'},
        {'subject': 'التعليم الفني والتدريب المهني في اليمن', 'url': 'TechnicalEducationAndVocationalTrainingInYemen', 'image': 'imgs/Journal-12-index.jpg', 'date': '25 سبتمبر 2025'},
        {'subject': 'التداخل والتجاوز في المهام والاختصاصات في الإدارة العامة باليمن', 'url': 'OverlapAndEncroachmentInTasksAndCompetencies', 'image': 'imgs/Journal-13-index.jpg', 'date': '25 سبتمبر 2025'},
        {'subject': 'المنظومة العدلية', 'url': 'TheJudicialSystem', 'image': 'imgs/Journal-14.jpg', 'date': '25 سبتمبر 2025'},
        {'subject': 'دور منظمات المجتمع المدني في التنمية المحلية', 'url': 'TheRoleOfCivilSocietyOrganizationsInLocalDevelopment', 'image': 'imgs/Journal-15-index.jpg', 'date': '25 سبتمبر 2025'},
        {'subject': 'أي دور للتعليم العالي بالمغرب في التنمية الاقتصادية', 'url': 'MoroccanHigherEducationInEconomicDevelopment', 'image': 'imgs/Journal-16-index.jpg', 'date': '25 سبتمبر 2025'}
    ]

    issue_four = [
        {'subject': 'التمكين الاقتصادي والاكتفاء الذاتي في اليمن', 'url': 'EconomicEmpowerment', 'image': 'imgs/Journal-17-index.jpg', 'date': '23 ديسمبر 2025'}, 
        {'subject': 'الأمن المائي في اليمن', 'url': 'WaterSecurityInYemen', 'image': 'imgs/Journal-18-index.jpg', 'date': '23 ديسمبر 2025'}, 
        {'subject': 'المنظمات الدولية ودورها التنموي', 'url': 'InternationalOrganizationsandTheirDevelopmentalRole', 'image': 'imgs/Journal-19-index.jpg', 'date': '23 ديسمبر 2025'}, 
        {'subject': 'جودة التعليم في التجربة الفنلندية', 'url': 'EducationalQualityintheFinnishExperience', 'image': 'imgs/Journal-20-index.jpg', 'date': '23 ديسمبر 2025'}, 
        {'subject': 'الأمن الغذائي في اليمن', 'url': 'FoodSecurityInYemen', 'image': 'imgs/Journal-21-index.jpg', 'date': '23 ديسمبر 2025'}, 
    ]

    issue_five = [
        {'subject': 'الأسر المنتجة ودورها في التنمية الاقتصادية للمجتمع', 'url': 'BusinessFamiliesAndTheirRoleInTheEconomicDevelopmentOfSociety', 'image': 'imgs/business_families_journal-index.jpg', 'date': '10 أبريل 2026'}, 
        {'subject': 'التحول الرقمي الحكومي في الیمن', 'url': 'GovernmentDigitalTransformationInYemen', 'image': 'imgs/government_digital_transformation_in_yemen-index.jpg', 'date': '10 أبريل 2026'}, 
        {'subject': 'الاقتصاد السياسي في اليمن', 'url': 'ThePoliticalEconomyInYemen', 'image': 'imgs/political_economy_in_yemen-index.jpg', 'date': '10 أبريل 2026'}, 
        {'subject': 'العرب والمسلمون في سنوات التَيه', 'url': 'ArabsAndMuslimsInTheYearsOfWandering', 'image': 'imgs/arabs_and_muslims_in_the_years_of_wandering-index.jpg', 'date': '10 أبريل 2026'}, 
        {'subject': 'الأكل والمنتجات الغذائية في سويسرا', 'url': 'FoodAndFoodProductsInSwitzerland ', 'image': 'imgs/food_and_food_products_in_switzerland-index.jpg', 'date': '10 أبريل 2026'}, 
    ]

    issue_six = [
        {'subject': 'عهد الإمام علي لمالك الأشتر', 'url': 'TheCovenantOfImamAliToMalikAlAshtar', 'image': 'imgs/the_covenant_of_Imam_Ali_to_Malik_al-Ashtar-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'نظم التكاليف والإنتاج وأثرها في تعزيز كفاءة الأداء المؤسسي', 'url': 'IntegratingModernCostSystemsLeanProduction', 'image': 'imgs/integrating_modern_cost_systems_lean_production-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'قواعد الإدارة والسياسة وإشكالية التوازن المؤسسي', 'url': 'TheRulesOfAdministrationAndPolitics', 'image': 'imgs/the_rules_of_administration_and_politics-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'الثقافة الاستهلاكية وانعكاساتها الاقتصادية على التنمية في اليمن', 'url': 'ConsumerCultureAndItsEconomicRepercussions', 'image': 'imgs/consumer_culture_and_its_economic_repercussions-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'التخطيط الحضري في اليمن في ضوء التجارب العالمية', 'url': 'UrbanPlanningInYemenInLightofGlobalExperiences', 'image': 'imgs/urban_planning_in_yemen-index.jpg', 'date': '1 أغسطس 2026'}, 
    ]
    
    issue_seven = [
        {'subject': 'أنظمة الدفع الإلكتروني والتطور المالي في اليمن', 'url': 'ElectronicPaymentSystemsAndFinancialDevelopmentInYemen', 'image': 'imgs/yemen_digital_payment_growth-index.jpg', 'date': '1 ديسمبر 2026'}, 
        {'subject': 'الوضع الصحي في اليمن', 'url': 'HealthSituationInYemen', 'image': 'imgs/health_situation_in_yemen-index.jpg', 'date': '1 ديسمبر 2026'}, 
        {'subject': 'دور التكامل بين الحوكمة والتنمية المستدامة في تعزيز كفاءة الأداء المؤسسي في اليمن', 'url': 'RoleOfIntegrationBetweenGovernanceAndSustainableDevelopment', 'image': 'imgs/role_of_integration_between_governance-index.jpg', 'date': '1 ديسمبر 2026'}, 
    ]
    

    context = {
        'issue_one': issue_one,
        'issue_two': issue_two,
        'issue_three': issue_three,
        'issue_four': issue_four,
        'issue_five': issue_five,
        'issue_six': issue_six,
        'issue_seven': issue_seven,
    }
    return render(request,'pages/journal_studies.html',context)

# issue_one
def social_market_economy(request):
    return render(request, 'pages/social_market_economy.html')

def agricultural_renaissance_in_yemen(request):
    return render(request, 'pages/agricultural_renaissance_in_yemen.html')

def judiciary_in_yemen(request):
    return render(request, 'pages/judiciary_in_yemen.html')

def jobs_in_yemen(request):
    return render(request, 'pages/jobs_in_yemen.html')

def hygiene_and_solid_waste_management(request):
    return render(request, 'pages/hygiene_and_solid_waste_management.html')

def educational_system_in_yemen(request):
    return render(request, 'pages/educational_system_in_yemen.html')

# issue_two
def begging_phenomenon_in_yemen(request):
    return render(request, 'pages/begging_phenomenon_in_yemen.html')

def local_governance_in_yemen(request):
    return render(request, 'pages/local_governance_in_yemen.html')

def effectiveness_of_the_judicial_and_oversight_system_in_yemen(request):
    return render(request, 'pages/effectiveness_of_the_judicial_and_oversight_system_in_yemen.html')

def social_health_insurance_in_yemen(request):
    return render(request, 'pages/social_health_insurance_in_yemen.html')

# issue_three
def dual_functional_for_administrative(request):
    return render(request, 'pages/dual_functional_for_administrative.html')

def technical_education_and_vocational_training_in_yemen(request):
    return render(request, 'pages/technical_education_and_vocational_training_in_yemen.html')

def overlap_and_encroachment_in_tasks_and_competencies(request):
    return render(request, 'pages/overlap_and_encroachment_in_tasks_and_competencies.html')

def the_judicial_system(request):
    return render(request, 'pages/the_judicial_system.html')

def civil_society_organizations(request):
    return render(request, 'pages/the_role_of_civil_Society_organizations_in_local_development.html')

def moroccan_higher_education_in_economic_development(request):
    return render(request, 'pages/moroccan_higher_education_in_economic_development.html')

# issue_four
def economic_empowerment(request):
    return render(request, 'pages/economic_empowerment_and_self-Sufficiency_in_yemen.html')

def water_security_in_yemen(request):
    return render(request, 'pages/water_security_in_yemen.html')

def international_organizations_and_their_developmental_role(request):
     return render(request, 'pages/international_organizations_and_their_developmental_role.html')

def educational_quality_in_the_finnish_experience(request):
    return render(request, 'pages/educational_quality_in_the_finnish_experience.html')

def food_security_in_yemen(request):
    return render(request, 'pages/food_security_in_yemen.html')

# issue_five
def business_families_and_their_role_in_the_economic_development_of_society(request):
    return render(request, 'pages/business_families_and_their_role_in_the_economic_development_of_society.html')

def government_digital_transformation_in_yemen(request):
    return render(request, 'pages/government_digital_transformation_in_yemen.html')

def the_political_economy_in_yemen(request):
    return render(request, 'pages/the_political_economy_in_yemen.html')

def arabs_and_muslims_in_the_years_of_wandering(request):
    return render(request, 'pages/arabs_and_muslims_in_the_years_of_wandering.html')

def food_and_food_products_in_switzerland(request):
    return render(request, 'pages/food_and_food_products_in_switzerland.html')

# issue_six
def covenant_of_Imam_Ali_to_Malik(request):
    return render(request, 'pages/covenant_of_imam_ali_to_malik_al_ashtar.html')

def integrating_modern_cost_systems_lean_production(request):
    return render(request, 'pages/integrating_modern_cost_systems_lean_production.html')

def the_rules_of_administration_and_politics(request):
    return render(request, 'pages/the_rules_of_administration_and_politics.html')

def consumer_culture_and_its_economic_repercussions(request):
    return render(request, 'pages/consumer_culture_and_its_economic_repercussions.html')

def urban_planning_in_yemen_in_light_of_global_experiences(request):
    return render(request, 'pages/urban_planning_in_yemen_in_light_of_global_experiences.html')

# issue_seven
def electronic_payment_systems_and_financial_development_in_yemen(request):
    return render(request, 'pages/electronic_payment_systems_and_financial_development_in_yemen.html')

def health_situation_in_yemen(request):
    return render(request, 'pages/health_situation_in_yemen.html')

def role_of_integration_between_governance_and_sustainable_development(request):
    return render(request, 'pages/role_of_integration_between_governance_and_sustainable_development.html')

def motion_graphics(request):
    content_type = request.GET.get("type", "all")
    data = []

    videos = [
        {
            "url": "/studies/31/",
            "video": "https://youtu.be/vj6Lhgzd3vU",
            "date": "2026-12-21",
            "subject": "كيف تحوّلت فيتنام من الفقر والمجاعة إلى قوة اقتصادية؟ قصة نهضة مذهلة!",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/30/",
            "video": "https://youtu.be/DGTyAOczdPo",
            "date": "2026-11-28",
            "subject": "كيف أصبحت أمريكا القوة الاقتصادية الأولى في العالم؟ السر وراء الهيمنة الاقتصادية!",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/29/",
            "video": "https://youtu.be/Dg_huWI9H1A",
            "date": "2026-11-15",
            "subject": "من الإبادة الجماعية إلى النهضة الاقتصادية.. كيف تغيرت رواندا؟",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/28/",
            "video": "https://youtu.be/x3Cr1UPkV2o",
            "date": "2026-10-17",
            "subject": "كيف تحولت كوريا الجنوبية من الفقر إلى قوة صناعية عالمية؟ | أسرار النهضة",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/27/",
            "video": "https://youtu.be/hfFEUfDu6No",
            "date": "2026-9-28",
            "subject": "كيف حوّلت فونتيرا الحليب إلى صناعة بمليارات الدولارات؟ | قصة نجاح نيوزيلندية مذهلة",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/26/",
            "video": "https://youtu.be/Bf95QieJGYE",
            "date": "2026-8-22",
            "subject": "كيف تُبنى الدولة القوية؟ سر المؤسسات التي تصنع المستقبل | بناء الدولة",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/25/",
            "video": "https://youtu.be/dtUw4ux4FdI",
            "date": "2026-8-8",
            "subject": "ماذا يحدث للدولة عندما يختفي مصدر دخلها الرئيسي؟ | الاقتصاد الريعي والاقتصاد المنتج",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/24/",
            "video": "https://youtu.be/wNWx0L3ltnk",
            "date": "2026-7-22",
            "subject": "كيف تبني الدول المتقدمة اقتصادًا قويًا؟ ولماذا يقود القطاع الخاص النمو؟",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/23/",
            "video": "https://youtu.be/zIGbTUS1bm0",
            "date": "2026-6-27",
            "subject": "لماذا تفشل خطط التنمية في الدول النامية؟",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/22/",
            "video": "https://youtu.be/JaZ5fysvQC8",
            "date": "2026-5-19",
            "subject": "سر نهضة سنغافورة: من دولة فقيرة إلى نموذج عالمي في الإدارة",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/21/",
            "video": "https://youtu.be/Ji6wBwXdVcM",
            "date": "2026-5-9",
            "subject": "كيف تبني الأسر المنتجة اقتصاد وطن؟ السر الذي بدأت به كبرى اقتصادات العالم!",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/20/",
            "video": "https://youtu.be/AqoC5ncdC6U",
            "date": "2026-4-20",
            "subject": "التنمية والإصلاح الإداري: لماذا يختلف الواقع عن المفترض في الدول؟",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/19/",
            "video": "https://youtu.be/HLOSdnOyy_4",
            "date": "2026-3-25",
            "subject": "كيف تبني سويسرا جيشها؟",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/18/",
            "video": "https://youtu.be/KKBdIw-aYlw",
            "date": "2026-2-24",
            "subject": "هل آن الأوان لتخفيف عبء الدولة؟ مستقبل التوظيف في يد القطاع الخاص!",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/17/",
            "video": "https://youtu.be/kwRoAZMJjIs",
            "date": "2026-2-7",
            "subject": "من البيروقراطية إلى الكفاءة: كيف تفكر الحكومات الحديثة؟",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/16/",
            "video": "https://youtu.be/2NQktms2hzU",
            "date": "2026-1-20",
            "subject": "التجربة التعليمية في فنلندا: تعليم بلا ضغط… ونتائج مذهلة",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/15/",
            "video": "https://youtu.be/oaIdb4uBwwg",
            "date": "2026-1-4",
            "subject": "الاقتصاد المقاوم: كيف تصمد الدول أمام الأزمات والعقوبات الاقتصادية؟",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/14/",
            "video": "https://youtu.be/12mo6GxiMxk",
            "date": "2025-12-16",
            "subject": "كوليندا كيتاروفيتش: امرأة كرواتيا الحديدية ونموذج القيادة النسوية في السياسة الأوروبية",
            "category": "influential_figures"
        },
        {
            "url": "/studies/13/",
            "video": "https://youtu.be/PlP0-APrXc4",
            "date": "2025-12-14",
            "subject": "حليمة يعقوب... حين تصنع الإرادة امرأة تقود دولة",
            "category": "influential_figures"
        },
        {
            "url": "/studies/12/",
            "video": "https://youtu.be/etbGugO-sK4",
            "date": "2025-11-17",
            "subject": "النقد الإلكتروني: رحلة التطور من الماضي إلى المستقبل | كيف تتغير النقود في عصر الرقمنة؟",
            "category": "techonlogy_and_digital_transformation"
        },
        {
            "url": "/studies/11/",
            "video": "https://youtu.be/-KX5ReklYLQ",
            "date": "2025-11-15",
            "subject": "رحلة حول العالم: أقوى أنظمة التأمين الصحي وكيف تعمل!",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/10/",
            "video": "https://youtu.be/UKRuYjkQKds",
            "date": "2025-11-11",
            "subject": "تحوّل مذهل… كيف نجحت نيوزيلندا في قلب موازين اقتصادها؟",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/9/",
            "video": "https://youtu.be/ssPY-RKGTis",
            "date": "2025-11-11",
            "subject": "الإصلاح الحكومي في اليابان: قرار واحد غيّر كل شيء!",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/8/",
            "video": "https://youtu.be/NGSkykmL_7s",
            "date": "2025-11-8",
            "subject": "أبرز تجارب الإصلاح الحكومي العالمية",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/7/",
            "video": "https://youtu.be/2Goy5n_CZgI",
            "date": "2025-10-4",
            "subject": "كيف نجحت كندا في تجاوز عجز الموازنة؟ تجربة المراجعة البرنامجية",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/6/",
            "video": "https://youtu.be/lZsi4SgiArk",
            "date": "2025-10-1",
            "subject": "رحلة الإصلاح الإداري في المملكة المتحدة: من التحديات إلى الإنجازات",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/5/",
            "video": "https://youtu.be/5JrQF9GTNYY",
            "date": "2025-09-22",
            "subject": "هل الثروة نعمة أم نقمة؟",
            "category": "policies_and_institutions"
        },
        {
            "url": "/studies/4/",
            "video": "https://youtu.be/6wWTygAX0eo",
            "date": "2025-09-20",
            "subject": "صناعة السيارات في المغرب",
            "category": "economy_and_development"
        },
        {
            "url": "/studies/3/",
            "video": "https://youtu.be/zod4jUphBr8",
            "date": "2025-09-18",
            "subject": "اليابان من الدمار إلى المعجزة الاقتصادية",
            "category": "economy_and_development"
        }, 
        {
            "url": "/studies/2/",
            "video": "https://youtu.be/kB3LgcKJtik",
            "date": "2025-09-16",
            "subject": "كيف انتقلت هولندا من المجاعة إلى قوة تصدير زراعي؟",
            "category": "agriculture_and_atural_resources"
        },
        {
            "url": "/studies/1/",
            "video": "https://youtu.be/QjvCn5TE5nQ",
            "date": "2025-09-14",
            "subject": "كيف هزمت بعض الدول الجفاف والعطش؟ دروس وتجارب ملهمة",
            "category": "agriculture_and_atural_resources"
        },
    ]
 
    if content_type == "all":
        data = list(videos)

    elif content_type == "influential-figures":
        for item in videos:
            if item['category'] == "influential_figures":
                data.append(item)

    elif content_type == "economy-and-development":
        for item in videos:
            if item['category'] == "economy_and_development":
                data.append(item)

    elif content_type == "agriculture-and-atural-resources":
        for item in videos:
            if item['category'] == "agriculture_and_atural_resources":
                data.append(item)

    elif content_type == "technology-and-digital-transformation":
        for item in videos:
            if item['category'] == "techonlogy_and_digital_transformation":
                data.append(item)

    elif content_type == "policies-and-institutions":
        for item in videos:
            if item['category'] == "policies_and_institutions":
                data.append(item)

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        for item in data:
            if 'youtu.be' in item['video']:
                video_id = item['video'].split('/')[-1].split('?')[0]
                item['video'] = video_id
        return JsonResponse(data, safe=False)

    # تحويل الروابط إلى embed
    for item in videos:
        if 'youtu.be' in item['video']:
            video_id = item['video'].split('/')[-1].split('?')[0]
            item['video'] = video_id

    query = request.GET.get("q", "")
    return render(request, "pages/motion_graphics.html", {
        "videos": json.dumps(videos, ensure_ascii=False),
        "query": query,
    })

def download_pdf (request, filename):
    return serve_pdf(request, filename)

# def motion_graphics_main(request):
#     videos = [
#         {
#             "url": "/studies/1/",
#             "video": "https://youtu.be/QjvCn5TE5nQ",
#             "date": "2025-09-14",
#             "subject": "كيف هزمت بعض الدول الجفاف والعطش؟ دروس وتجارب ملهمة"
#         },
#         {
#             "url": "/studies/2/",
#             "video": "https://youtu.be/kB3LgcKJtik",
#             "date": "2025-09-16",
#             "subject": "كيف انتقلت هولندا من المجاعة إلى قوة تصدير زراعي؟"
#         },
#         {
#             "url": "/studies/3/",
#             "video": "https://youtu.be/zod4jUphBr8",
#             "date": "2025-09-18",
#             "subject": "اليابان من الدمار إلى المعجزة الاقتصادية"
#         },
#     ]

#     # تحويل الروابط إلى embed
#     for item in videos:
#         if 'youtu.be' in item['video']:
#             video_id = item['video'].split('/')[-1].split('?')[0]
#             item['video'] = f"https://www.youtube.com/embed/{video_id}"

#     return JsonResponse(list(videos), safe=False)


def search(request):
    query = request.GET.get('q', '')  # كلمة البحث
    content_type = request.GET.get("type", "study")
    dark_mode = request.GET.get('dark_mode')
    db_studies_results = Studies.objects.all()
    osus_journals_results = []
    infographs_results = []
    videos_results = []
    page_obj = None
    
    # print("dark_mode:", dark_mode)
    if query:
       db_studies_results = db_studies_results.filter(Q(subject__icontains=query))
    

    issue = [
        {'subject': 'اقتصاد السوق الاجتماعي', 'url': 'SocialMarketEconomy', 'image': 'Journal-01-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'النهضة الزراعية في اليمن', 'url': 'AgriculturalRenaissanceInYemen', 'image': 'Journal-02-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'النظام التعليمي في اليمن', 'url': 'EducationalSystemInYemen', 'image': 'Journal-03-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'القضاء في اليمن', 'url': 'JudiciaryInYemen', 'image': 'Journal-04-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject':'الوظائف في اليمن', 'url': 'JobsInYemen', 'image': 'Journal-05-index.jpg', 'date': '20 مارس  2025', 'from_db': ' False'},
        {'subject': 'النظافة وإدارة النفايات الصلبة', 'url': 'HygieneAndSolidWasteManagement', 'image': 'Journal-06-index.jpg', 'date': '20 مارس  2025', 'from_db': False},
        {'subject': 'ظاهرة التسول في اليمن', 'url': 'BeggingPhenomenonInYemen', 'image': 'Journal-7-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},
        {'subject': 'الإدارة المحلية في اليمن', 'url': 'LocalGovernanceInYemen', 'image': 'Journal-8.png', 'date': '15 يونيو  2025', 'from_db': False},   
        {'subject': 'فاعلية المنظومة العدلية والرقابية في اليمن', 'url': 'EffectivenessOfTheJudicialAndOversightSystemInYemen', 'image': 'Journal-9-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},
        {'subject': 'التأمين الصحي الاجتماعي في اليمن', 'url': 'SocialHealthInsuranceInYemen', 'image': 'Journal-10-index.jpg', 'date': '15 يونيو  2025', 'from_db': False},
        {'subject': 'أثر الازدواج الوظيفي للقيادة الإدارية على جودة اتخاذ القرار والعمل المؤسسي', 'url': 'DualFunctionalForAdministrative', 'image': 'Journal-11-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'التعليم الفني والتدريب المهني في اليمن', 'url': 'TechnicalEducationAndVocationalTrainingInYemen', 'image': 'Journal-12-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'التداخل والتجاوز في المهام والاختصاصات في الإدارة العامة باليمن', 'url': 'OverlapAndEncroachmentInTasksAndCompetencies', 'image': 'Journal-13-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'المنظومة العدلية', 'url': 'TheJudicialSystem', 'image': 'Journal-14.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'دور منظمات المجتمع المدني في التنمية المحلية', 'url': 'TheRoleOfCivilSocietyOrganizationsInLocalDevelopment', 'image': 'Journal-15-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'أي دور للتعليم العالي بالمغرب في التنمية الاقتصادية', 'url': 'MoroccanHigherEducationInEconomicDevelopment', 'image': 'Journal-16-index.jpg', 'date': '25 سبتمبر 2025', 'from_db': False},
        {'subject': 'التمكين الاقتصادي والاكتفاء الذاتي في اليمن', 'url': 'EconomicEmpowerment', 'image': 'Journal-17-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'الأمن المائي في اليمن', 'url': 'WaterSecurityInYemen', 'image': 'Journal-18-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'المنظمات الدولية ودورها التنموي', 'url': 'InternationalOrganizationsandTheirDevelopmentalRole', 'image': 'Journal-19-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False},
        {'subject': 'جودة التعليم في التجربة الفنلندية', 'url': 'EducationalQualityintheFinnishExperience', 'image': 'Journal-20-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False}, 
        {'subject': 'الأمن الغذائي في اليمن', 'url': 'FoodSecurityInYemen', 'image': 'Journal-21-index.jpg', 'date': '23 ديسمبر 2025', 'from_db': False},
        {'subject': 'الأسر المنتجة ودورها في التنمية الاقتصادية للمجتمع', 'url': 'BusinessFamiliesAndTheirRoleInTheEconomicDevelopmentOfSociety', 'image': 'business_families_journal-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'التحول الرقمي الحكومي في الیمن', 'url': 'GovernmentDigitalTransformationInYemen', 'image': 'government_digital_transformation_in_yemen-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'الاقتصاد السياسي في اليمن', 'url': 'ThePoliticalEconomyInYemen', 'image': 'political_economy_in_yemen-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'العرب والمسلمون في سنوات التَيه', 'url': 'ArabsAndMuslimsInTheYearsOfWandering', 'image': 'arabs_and_muslims_in_the_years_of_wandering-index.jpg', 'date': '10 أبريل 2026', 'from_db': False}, 
        {'subject': 'الأكل والمنتجات الغذائية في سويسرا', 'url': 'FoodAndFoodProductsInSwitzerland ', 'image': 'food_and_food_products_in_switzerland-index.jpg', 'date': '10 أبريل 2026', 'from_db': False},
        {'subject': 'عهد الإمام علي لمالك الأشتر', 'url': 'TheCovenantOfImamAliToMalikAlAshtar', 'image': 'the_covenant_of_Imam_Ali_to_Malik_al-Ashtar-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'نظم التكاليف والإنتاج وأثرها في تعزيز كفاءة الأداء المؤسسي', 'url': 'IntegratingModernCostSystemsLeanProduction', 'image': 'integrating_modern_cost_systems_lean_production-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'قواعد الإدارة والسياسة وإشكالية التوازن المؤسسي', 'url': 'TheRulesOfAdministrationAndPolitics', 'image': 'the_rules_of_administration_and_politics-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'الثقافة الاستهلاكية وانعكاساتها الاقتصادية على التنمية في اليمن', 'url': 'ConsumerCultureAndItsEconomicRepercussions', 'image': 'consumer_culture_and_its_economic_repercussions-index.jpg', 'date': '1 أغسطس 2026'}, 
        {'subject': 'التخطيط الحضري في اليمن في ضوء التجارب العالمية', 'url': 'UrbanPlanningInYemenInLightofGlobalExperiences', 'image': 'urban_planning_in_yemen-index.jpg', 'date': '1 أغسطس 2026'}, 
    ]

    if query:
        for item in issue:
            if query in item['subject']:
               osus_journals_results.append(item)

    if query:
        for item in infographs :
            if query in item['title']:
                infographs_results.append(item)

    
    videos = [
        {
            "url": "/studies/31/",
            "video": "https://youtu.be/vj6Lhgzd3vU",
            "date": "2026-12-21",
            "subject": "كيف تحوّلت فيتنام من الفقر والمجاعة إلى قوة اقتصادية؟ قصة نهضة مذهلة!"
        },
        {
            "url": "/studies/30/",
            "video": "https://youtu.be/DGTyAOczdPo",
            "date": "2026-11-28",
            "subject": "كيف أصبحت أمريكا القوة الاقتصادية الأولى في العالم؟ السر وراء الهيمنة الاقتصادية!"
        },
        {
            "url": "/studies/29/",
            "video": "https://youtu.be/Dg_huWI9H1A",
            "date": "2026-11-15",
            "subject": "من الإبادة الجماعية إلى النهضة الاقتصادية.. كيف تغيرت رواندا؟"
        },
        {
            "url": "/studies/28/",
            "video": "https://youtu.be/x3Cr1UPkV2o",
            "date": "2026-10-17",
            "subject": "كيف تحولت كوريا الجنوبية من الفقر إلى قوة صناعية عالمية؟ | أسرار النهضة"
        },
        {
            "url": "/studies/27/",
            "video": "https://youtu.be/hfFEUfDu6No",
            "date": "2026-9-28",
            "subject": "كيف حوّلت فونتيرا الحليب إلى صناعة بمليارات الدولارات؟ | قصة نجاح نيوزيلندية مذهلة"
        },
        {
            "url": "/studies/26/",
            "video": "https://youtu.be/Bf95QieJGYE",
            "date": "2026-8-22",
            "subject": "كيف تُبنى الدولة القوية؟ سر المؤسسات التي تصنع المستقبل | بناء الدولة"
        },
        {
            "url": "/studies/25/",
            "video": "https://youtu.be/dtUw4ux4FdI",
            "date": "2026-8-8",
            "subject": "ماذا يحدث للدولة عندما يختفي مصدر دخلها الرئيسي؟ | الاقتصاد الريعي والاقتصاد المنتج"
        },
        {
            "url": "/studies/24/",
            "video": "https://youtu.be/wNWx0L3ltnk",
            "date": "2026-7-22",
            "subject": "كيف تبني الدول المتقدمة اقتصادًا قويًا؟ ولماذا يقود القطاع الخاص النمو؟"
        },
        {
            "url": "/studies/23/",
            "video": "https://youtu.be/zIGbTUS1bm0",
            "date": "2026-6-27",
            "subject": "لماذا تفشل خطط التنمية في الدول النامية؟"
        },
        {
            "url": "/studies/22/",
            "video": "https://youtu.be/JaZ5fysvQC8",
            "date": "2026-5-19",
            "subject": "سر نهضة سنغافورة: من دولة فقيرة إلى نموذج عالمي في الإدارة"
        },
        {
            "url": "/studies/21/",
            "video": "https://youtu.be/Ji6wBwXdVcM",
            "date": "2026-5-9",
            "subject": "كيف تبني الأسر المنتجة اقتصاد وطن؟ السر الذي بدأت به كبرى اقتصادات العالم!"
        },
        {
            "url": "/studies/20/",
            "video": "https://youtu.be/AqoC5ncdC6U",
            "date": "2026-4-20",
            "subject": "التنمية والإصلاح الإداري: لماذا يختلف الواقع عن المفترض في الدول؟"
        },
        {
            "url": "/studies/19/",
            "video": "https://youtu.be/HLOSdnOyy_4",
            "date": "2026-3-25",
            "subject": "كيف تبني سويسرا جيشها؟"
        },
        {
            "url": "/studies/18/",
            "video": "https://youtu.be/KKBdIw-aYlw",
            "date": "2026-2-24",
            "subject": "هل آن الأوان لتخفيف عبء الدولة؟ مستقبل التوظيف في يد القطاع الخاص!"
        },
        {
            "url": "/studies/17/",
            "video": "https://youtu.be/kwRoAZMJjIs",
            "date": "2026-2-7",
            "subject": "من البيروقراطية إلى الكفاءة: كيف تفكر الحكومات الحديثة؟"
        },
        {
            "url": "/studies/16/",
            "video": "https://youtu.be/2NQktms2hzU",
            "date": "2026-1-20",
            "subject": "التجربة التعليمية في فنلندا: تعليم بلا ضغط… ونتائج مذهلة"
        },
        {
            "url": "/studies/15/",
            "video": "https://youtu.be/oaIdb4uBwwg",
            "date": "2026-1-4",
            "subject": "الاقتصاد المقاوم: كيف تصمد الدول أمام الأزمات والعقوبات الاقتصادية؟"
        },
        {
            "url": "/studies/14/",
            "video": "https://youtu.be/12mo6GxiMxk",
            "date": "2025-12-16",
            "subject": "كوليندا كيتاروفيتش: امرأة كرواتيا الحديدية ونموذج القيادة النسوية في السياسة الأوروبية"
        },
        {
            "url": "/studies/13/",
            "video": "https://youtu.be/PlP0-APrXc4",
            "date": "2025-12-14",
            "subject": "حليمة يعقوب... حين تصنع الإرادة امرأة تقود دولة"
        },
        {
            "url": "/studies/12/",
            "video": "https://youtu.be/etbGugO-sK4",
            "date": "2025-11-17",
            "subject": "النقد الإلكتروني: رحلة التطور من الماضي إلى المستقبل | كيف تتغير النقود في عصر الرقمنة؟"
        },
        {
            "url": "/studies/11/",
            "video": "https://youtu.be/-KX5ReklYLQ",
            "date": "2025-11-15",
            "subject": "رحلة حول العالم: أقوى أنظمة التأمين الصحي وكيف تعمل!"
        },
        {
            "url": "/studies/10/",
            "video": "https://youtu.be/UKRuYjkQKds",
            "date": "2025-11-11",
            "subject": "تحوّل مذهل… كيف نجحت نيوزيلندا في قلب موازين اقتصادها؟"
        },
        {
            "url": "/studies/9/",
            "video": "https://youtu.be/ssPY-RKGTis",
            "date": "2025-11-11",
            "subject": "الإصلاح الحكومي في اليابان: قرار واحد غيّر كل شيء!"
        },
        {
            "url": "/studies/8/",
            "video": "https://youtu.be/NGSkykmL_7s",
            "date": "2025-11-8",
            "subject": "أبرز تجارب الإصلاح الحكومي العالمية"
        },
        {
            "url": "/studies/7/",
            "video": "https://youtu.be/2Goy5n_CZgI",
            "date": "2025-10-4",
            "subject": "كيف نجحت كندا في تجاوز عجز الموازنة؟ تجربة المراجعة البرنامجية"
        },
        {
            "url": "/studies/6/",
            "video": "https://youtu.be/lZsi4SgiArk",
            "date": "2025-10-1",
            "subject": "رحلة الإصلاح الإداري في المملكة المتحدة: من التحديات إلى الإنجازات"
        },
        {
            "url": "/studies/5/",
            "video": "https://youtu.be/5JrQF9GTNYY",
            "date": "2025-09-22",
            "subject": "هل الثروة نعمة أم نقمة؟"
        },
        {
            "url": "/studies/4/",
            "video": "https://youtu.be/6wWTygAX0eo",
            "date": "2025-09-20",
            "subject": "صناعة السيارات في المغرب"
        },
        {
            "url": "/studies/3/",
            "video": "https://youtu.be/zod4jUphBr8",
            "date": "2025-09-18",
            "subject": "اليابان من الدمار إلى المعجزة الاقتصادية"
        }, 
        {
            "url": "/studies/2/",
            "video": "https://youtu.be/kB3LgcKJtik",
            "date": "2025-09-16",
            "subject": "كيف انتقلت هولندا من المجاعة إلى قوة تصدير زراعي؟"
        },
        {
            "url": "/studies/1/",
            "video": "https://youtu.be/QjvCn5TE5nQ",
            "date": "2025-09-14",
            "subject": "كيف هزمت بعض الدول الجفاف والعطش؟ دروس وتجارب ملهمة"
        },
    ]

    if query:
        for item in videos:
            if query in item['subject']:
               videos_results.append(item)

    # تحويل الروابط إلى embed
    for item in videos_results:
        if 'youtu.be' in item['video']:
            video_id = item['video'].split('/')[-1].split('?')[0]
            item['video'] = video_id
    

    template = "partials/search/study_results.html"
    if query == "":
        content_type = "none"

    if content_type == "study" and query != "":
        paginator = Paginator(db_studies_results, 10)  # 10 نتائج في كل مرة
        page_number = request.GET.get('page', 1)
        try:
            page_obj = paginator.page(page_number)
        except EmptyPage:
            return HttpResponse("")

    elif content_type == "Osusstudy":
        paginator = Paginator(osus_journals_results, 10)  # 10 نتائج في كل مرة
        page_number = request.GET.get('page', 1)
        try:
            page_obj = paginator.page(page_number)
        except EmptyPage:
            return HttpResponse("")
        template = "partials/search/journals_results.html"
        
    elif content_type == "infographic" :
        paginator = Paginator(infographs_results, 10)  # 10 نتائج في كل مرة
        page_number = request.GET.get('page', 1)
        try:
            page_obj = paginator.page(page_number)
        except EmptyPage:
            return HttpResponse("")
        template = "partials/search/infographs_results.html"
        
    elif content_type == "video" :
        paginator = Paginator(videos_results, 10)  # 10 نتائج في كل مرة
        page_number = request.GET.get('page', 1)
        try:
            page_obj = paginator.page(page_number)
        except EmptyPage:
            return HttpResponse("")
        template = "partials/search/videos_results.html"
    

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return render(
            request,
            template,
            {"page": page_obj, "query": query, "content_type": content_type, "dark_mode": dark_mode}
        )
    
    return render(request, 'pages/search_page.html', {"page": page_obj, "query": query, "content_type": content_type, "dark_mode": dark_mode})