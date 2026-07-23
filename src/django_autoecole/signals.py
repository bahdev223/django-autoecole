from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from django_autoecole.models import DossierAutoEcole


PERMISSIONS = {
    # Dossiers
    "open_dossier": "Peut ouvrir un dossier",
    "suspend_dossier": "Peut suspendre un dossier",
    "resume_dossier": "Peut reprendre un dossier",
    "mark_dossier_exam_ready": "Peut déclarer un dossier prêt pour l'examen",
    "cancel_dossier": "Peut annuler un dossier",
    "close_dossier": "Peut clôturer un dossier",
    # Leçons
    "confirm_lecon": "Peut confirmer une leçon",
    "start_lecon": "Peut démarrer une leçon",
    "complete_lecon": "Peut terminer une leçon",
    "cancel_lecon": "Peut annuler une leçon",
    "postpone_lecon": "Peut reporter une leçon",
    "mark_candidate_absent": "Peut marquer l'absence du candidat",
    "mark_instructor_absent": "Peut marquer l'absence du moniteur",
    # Véhicules
    "reserve_vehicule": "Peut réserver un véhicule",
    "mark_vehicle_maintenance": "Peut mettre en entretien",
    "mark_vehicle_broken": "Peut déclarer en panne",
    "restore_vehicle": "Peut rendre disponible",
    # Examens
    "confirm_examen": "Peut confirmer un examen",
    "mark_exam_attended": "Peut marquer présenté",
    "mark_exam_absent": "Peut marquer absent",
    "record_exam_result": "Peut enregistrer un résultat",
}


@receiver(post_migrate, sender=DossierAutoEcole)
def creer_permissions_autoecole(sender, **kwargs):
    ct, _ = ContentType.objects.get_or_create(
        app_label="django_autoecole",
        model="dossierautoecole",
    )
    for codename, name in PERMISSIONS.items():
        Permission.objects.get_or_create(
            codename=f"autoecole_{codename}",
            content_type=ct,
            defaults={"name": name},
        )
