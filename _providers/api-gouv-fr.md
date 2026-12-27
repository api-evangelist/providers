---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: api.gouv.fr Agentic Access
  operation_count: 358
  slug: api-gouv-fr-agentic-access
  summary_line: 358 operations · 118 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 0
  description: Access type related operations
  name: api.gouv.fr Access Type API
  slug: api-gouv-fr-access-type-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Attestations sociales et fiscales API from api.gouv.fr — 10 operation(s) for attestations sociales et fiscales.
  name: api.gouv.fr Attestations sociales et fiscales API
  slug: api-gouv-fr-attestations-sociales-et-fiscales-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Avatars
  name: api.gouv.fr Avatars API
  slug: api-gouv-fr-avatars-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Certifications professionnelles API from api.gouv.fr — 6 operation(s) for certifications professionnelles.
  name: api.gouv.fr Certifications professionnelles API
  slug: api-gouv-fr-certifications-professionnelles-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 1
  description: Contact points related operations
  name: api.gouv.fr Contacts API
  slug: api-gouv-fr-contacts-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 0
  description: Dataservices related operations (beta)
  name: api.gouv.fr Dataservices API
  slug: api-gouv-fr-dataservices-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 2
  description: Dataset related operations
  name: api.gouv.fr Datasets API
  slug: api-gouv-fr-datasets-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 0
  description: Discussion related operations
  name: api.gouv.fr Discussions API
  slug: api-gouv-fr-discussions-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  conformant_ops: 2
  description: The Disponibilité API from api.gouv.fr — 8 operation(s) for disponibilité.
  name: api.gouv.fr Disponibilité API
  slug: api-gouv-fr-disponibilite-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Extrait d'immatriculation véhicule API from api.gouv.fr — 1 operation(s) for extrait d'immatriculation véhicule.
  name: api.gouv.fr Extrait d'immatriculation véhicule API
  slug: api-gouv-fr-extrait-d-immatriculation-vehicule-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Géoplateforme related operations
  name: api.gouv.fr Geopf API
  slug: api-gouv-fr-geopf-api
- baseURL: https://geo.api.gouv.fr
  baseurl_source: declared
  description: French administrative geography from Etalab -- search and look up communes, associated and delegated communes, EPCI, départements and régions by name, code, postal code or coordinates. Open, no key re
  name: API Géo
  slug: api-gouv-fr-geo-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  conformant_ops: 0
  description: Harvest related operations
  name: api.gouv.fr Harvest API
  slug: api-gouv-fr-harvest-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Images shown in a content
  name: api.gouv.fr Images API
  slug: api-gouv-fr-images-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Informations financières API from api.gouv.fr — 6 operation(s) for informations financières.
  name: api.gouv.fr Informations financières API
  slug: api-gouv-fr-informations-financieres-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Informations générales API from api.gouv.fr — 33 operation(s) for informations générales.
  name: api.gouv.fr Informations générales API
  slug: api-gouv-fr-informations-generales-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Jeton API from api.gouv.fr — 1 operation(s) for jeton.
  name: api.gouv.fr Jeton API
  slug: api-gouv-fr-jeton-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Connected user related operations
  name: api.gouv.fr Me API
  slug: api-gouv-fr-me-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Notifications API
  name: api.gouv.fr Notifications API
  slug: api-gouv-fr-notifications-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Organization related operations
  name: api.gouv.fr Organizations API
  slug: api-gouv-fr-organizations-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Paiements versés par France Travail API from api.gouv.fr — 1 operation(s) for paiements versés par france travail.
  name: api.gouv.fr Paiements versés par France Travail API
  slug: api-gouv-fr-paiements-verses-par-france-travail-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Participation familiale EAJE API from api.gouv.fr — 2 operation(s) for participation familiale eaje.
  name: api.gouv.fr Participation familiale EAJE API
  slug: api-gouv-fr-participation-familiale-eaje-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Posts related operations
  name: api.gouv.fr Posts API
  slug: api-gouv-fr-posts-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Privileges API from api.gouv.fr — 1 operation(s) for privileges.
  name: api.gouv.fr Privileges API
  slug: api-gouv-fr-privileges-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Prochainement API from api.gouv.fr — 3 operation(s) for prochainement.
  name: api.gouv.fr Prochainement API
  slug: api-gouv-fr-prochainement-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Proconnect related operations
  name: api.gouv.fr Proconnect API
  slug: api-gouv-fr-proconnect-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Quotient familial CAF & MSA API from api.gouv.fr — 2 operation(s) for quotient familial caf & msa.
  name: api.gouv.fr Quotient familial CAF & MSA API
  slug: api-gouv-fr-quotient-familial-caf-msa-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: User reported objects related operations (beta)
  name: api.gouv.fr Reports API
  slug: api-gouv-fr-reports-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Reuse related operations
  name: api.gouv.fr Reuses API
  slug: api-gouv-fr-reuses-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Site global namespace
  name: api.gouv.fr Site API
  slug: api-gouv-fr-site-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Spatial references
  name: api.gouv.fr Spatial API
  slug: api-gouv-fr-spatial-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Allocation Adulte Handicapé (AAH) API from api.gouv.fr — 2 operation(s) for statut allocation adulte handicapé (aah).
  name: api.gouv.fr Statut Allocation Adulte Handicapé (AAH) API
  slug: api-gouv-fr-statut-allocation-adulte-handicape-aah-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Allocation d'Éducation de l'Enfant Handicapé (AEEH) API from api.gouv.fr — 2 operation(s) for statut allocation d'éducation de l'enfant handicapé (aeeh).
  name: api.gouv.fr Statut Allocation d'Éducation de l'Enfant Handicapé (AEEH) API
  slug: api-gouv-fr-statut-allocation-d-education-de-l-enfant-handicape-aeeh-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Allocation de Rentrée Scolaire (ARS) API from api.gouv.fr — 2 operation(s) for statut allocation de rentrée scolaire (ars).
  name: api.gouv.fr Statut Allocation de Rentrée Scolaire (ARS) API
  slug: api-gouv-fr-statut-allocation-de-rentree-scolaire-ars-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Allocation Soutien Familial (ASF) API from api.gouv.fr — 2 operation(s) for statut allocation soutien familial (asf).
  name: api.gouv.fr Statut Allocation Soutien Familial (ASF) API
  slug: api-gouv-fr-statut-allocation-soutien-familial-asf-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Complémentaire Santé Solidaire (C2S) API from api.gouv.fr — 2 operation(s) for statut complémentaire santé solidaire (c2s).
  name: api.gouv.fr Statut Complémentaire Santé Solidaire (C2S) API
  slug: api-gouv-fr-statut-complementaire-sante-solidaire-c2s-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut demandeurs d'emploi API from api.gouv.fr — 1 operation(s) for statut demandeurs d'emploi.
  name: api.gouv.fr Statut demandeurs d'emploi API
  slug: api-gouv-fr-statut-demandeurs-d-emploi-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut élève scolarisé API from api.gouv.fr — 3 operation(s) for statut élève scolarisé.
  name: api.gouv.fr Statut élève scolarisé API
  slug: api-gouv-fr-statut-eleve-scolarise-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Prime Activité API from api.gouv.fr — 2 operation(s) for statut prime activité.
  name: api.gouv.fr Statut Prime Activité API
  slug: api-gouv-fr-statut-prime-activite-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Revenu Solidarité Active (RSA) API from api.gouv.fr — 2 operation(s) for statut revenu solidarité active (rsa).
  name: api.gouv.fr Statut Revenu Solidarité Active (RSA) API
  slug: api-gouv-fr-statut-revenu-solidarite-active-rsa-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut service civique API from api.gouv.fr — 2 operation(s) for statut service civique.
  name: api.gouv.fr Statut service civique API
  slug: api-gouv-fr-statut-service-civique-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Service national API from api.gouv.fr — 2 operation(s) for statut service national.
  name: api.gouv.fr Statut Service national API
  slug: api-gouv-fr-statut-service-national-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut Sportif API from api.gouv.fr — 1 operation(s) for statut sportif.
  name: api.gouv.fr Statut Sportif API
  slug: api-gouv-fr-statut-sportif-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut étudiant API from api.gouv.fr — 3 operation(s) for statut étudiant.
  name: api.gouv.fr Statut étudiant API
  slug: api-gouv-fr-statut-etudiant-api
- baseURL: https://particulier.api.gouv.fr
  baseurl_source: declared
  description: The Statut étudiant boursier API from api.gouv.fr — 9 operation(s) for statut étudiant boursier.
  name: api.gouv.fr Statut étudiant boursier API
  slug: api-gouv-fr-statut-etudiant-boursier-api
- baseURL: https://entreprise.api.gouv.fr
  baseurl_source: declared
  description: The Subventions des associations API from api.gouv.fr — 1 operation(s) for subventions des associations.
  name: api.gouv.fr Subventions des associations API
  slug: api-gouv-fr-subventions-des-associations-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Tags related operations
  name: api.gouv.fr Tags API
  slug: api-gouv-fr-tags-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: The transfer API from api.gouv.fr — 2 operation(s) for transfer.
  name: api.gouv.fr Transfer API
  slug: api-gouv-fr-transfer-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: User related operations
  name: api.gouv.fr Users API
  slug: api-gouv-fr-users-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Visualizations related operations
  name: api.gouv.fr Visualizations API
  slug: api-gouv-fr-visualizations-api
- baseURL: https://www.data.gouv.fr/api/1
  baseurl_source: declared
  description: Asynchronous workers related operations
  name: api.gouv.fr Workers API
  slug: api-gouv-fr-workers-api
artifact_total: 121
common:
- group: other
  href: https://artifacts.apis.io/api-gouv-fr/capabilities/api-gouv-fr-capability-edges.yml
  title: api.gouv.fr Business Capability Map
  type: CapabilityMap
  url: capabilities/api-gouv-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/api-gouv-fr/mcp/api-gouv-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/api-gouv-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/mcp/api-gouv-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/api-gouv-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/mcp/data-gouv-fr-mcp.yml
  title: data.gouv.fr MCP Server
  type: MCPServer
  url: mcp/data-gouv-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/agentic-access/api-gouv-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-gouv-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/api-gouv-fr/rate-limits/api-gouv-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-gouv-fr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/rules/api-gouv-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/api-gouv-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/json-ld/api-gouv-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api-gouv-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/vocabulary/api-gouv-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-gouv-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/data-model/api-gouv-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-gouv-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/conventions/api-gouv-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-gouv-fr-conventions.yml
- group: start
  href: https://artifacts.apis.io/api-gouv-fr/sandbox/api-gouv-fr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/api-gouv-fr-sandbox.yml
- group: operate
  title: API Entreprise Nouveautés
  type: ChangeLog
  url: https://entreprise.api.gouv.fr/nouveautes
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/lifecycle/api-gouv-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-gouv-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/errors/api-gouv-fr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-gouv-fr-error-codes.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/errors/api-gouv-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-gouv-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-gouv-fr/conformance/api-gouv-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-gouv-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/llms/api-gouv-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-gouv-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/api-gouv-fr/well-known/api-gouv-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api-gouv-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/api-gouv-fr/hosts/api-gouv-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-gouv-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-gouv-fr/vendors/api-gouv-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-gouv-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/api-gouv-fr/authentication/api-gouv-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-gouv-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/api-gouv-fr/security/api-gouv-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-gouv-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.data.gouv.fr/dataservices
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.data.gouv.fr/dataservices
- group: docs
  title: ''
  type: Documentation
  url: https://guides.data.gouv.fr/api
- group: docs
  title: ''
  type: APIReference
  url: https://guides.data.gouv.fr/api-de-data.gouv.fr/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datagouv
- group: start
  title: ''
  type: SignUp
  url: https://www.data.gouv.fr/register?next=/dataservices
- group: operate
  title: ''
  type: Support
  url: https://www.data.gouv.fr/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.data.gouv.fr/pages/legal/legal-notice
- group: commercial
  title: API Entreprise données personnelles
  type: PrivacyPolicy
  url: https://entreprise.api.gouv.fr/donnees_personnelles
- group: commercial
  title: API Particulier données personnelles
  type: PrivacyPolicy
  url: https://particulier.api.gouv.fr/donnees_personnelles
- group: operate
  title: ''
  type: StatusPage
  url: https://status.particulier.api.gouv.fr/
- group: operate
  title: ''
  type: Forum
  url: https://forum.data.gouv.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.data.gouv.fr/posts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/data-gouv-fr/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@data-gouv-fr
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datagouv/datagouv-skill
created: '2026-11-11'
description: api.gouv.fr is the French State's catalogue of public APIs, run by the Direction interministérielle du numérique (DINUM). Since its merger into data.gouv.fr, api.gouv.fr redirects (HTTP 301) to www.data.gouv.fr/dataservices, which lists 1,259 public APIs from administrations and civil society, queryable through the data.gouv.fr (uData) API. The api.gouv.fr family also operates the restricted API Entreprise and API Particulier bundles, which give authorised administrations access to company and citizen administrative data under DataPass habilitation.
image: https://www.data.gouv.fr/_og/d/c_MainPage.takumi%2Ctitle_API%2Curi_~L2RhdGFzZXJ2aWNlcw%2Cp_Ii9kYXRhc2VydmljZXMi%2Cs_9BbTDxDR2-q2mqxK.png
json_schemas:
- name: ActivityPage
  property_count: 6
  slug: api-gouv-fr-activity-page
- name: ApiTokenCreated
  property_count: 11
  slug: api-gouv-fr-api-token-created
- name: CatalogSchema
  property_count: 15
  slug: api-gouv-fr-catalog-schema
- name: ChartPage
  property_count: 6
  slug: api-gouv-fr-chart-page
- name: CommunityResourcePage
  property_count: 6
  slug: api-gouv-fr-community-resource-page
- name: CommunityResource
  property_count: 24
  slug: api-gouv-fr-community-resource
- name: ContactPointPage
  property_count: 6
  slug: api-gouv-fr-contact-point-page
- name: ContactPointRoles
  property_count: 2
  slug: api-gouv-fr-contact-point-roles
- name: DataserviceDatasetsAdd
  property_count: 1
  slug: api-gouv-fr-dataservice-datasets-add
- name: DataservicePage
  property_count: 6
  slug: api-gouv-fr-dataservice-page
- name: DataserviceReference
  property_count: 5
  slug: api-gouv-fr-dataservice-reference
- name: DataserviceSuggestion
  property_count: 5
  slug: api-gouv-fr-dataservice-suggestion
- name: DatasetPage
  property_count: 6
  slug: api-gouv-fr-dataset-page
- name: DatasetReference
  property_count: 2
  slug: api-gouv-fr-dataset-reference
- name: Dataset
  property_count: 41
  slug: api-gouv-fr-dataset
- name: DiscussionEditComment
  property_count: 1
  slug: api-gouv-fr-discussion-edit-comment
- name: DiscussionEdit
  property_count: 1
  slug: api-gouv-fr-discussion-edit
- name: DiscussionPage
  property_count: 6
  slug: api-gouv-fr-discussion-page
- name: DiscussionResponse
  property_count: 3
  slug: api-gouv-fr-discussion-response
- name: DiscussionStart
  property_count: 5
  slug: api-gouv-fr-discussion-start
- name: FollowPage
  property_count: 6
  slug: api-gouv-fr-follow-page
- name: GeoGranularity
  property_count: 2
  slug: api-gouv-fr-geo-granularity
- name: GeoJSONFeatureCollection
  property_count: 2
  slug: api-gouv-fr-geo-jsonfeature-collection
- name: GeoLevel
  property_count: 2
  slug: api-gouv-fr-geo-level
- name: GeopfDatasetStatus
  property_count: 4
  slug: api-gouv-fr-geopf-dataset-status
- name: GeopfDatastore
  property_count: 3
  slug: api-gouv-fr-geopf-datastore
- name: GeopfPushRequest
  property_count: 1
  slug: api-gouv-fr-geopf-push-request
- name: GeopfStatus
  property_count: 2
  slug: api-gouv-fr-geopf-status
- name: GeopfTask
  property_count: 1
  slug: api-gouv-fr-geopf-task
- name: HarvestBackend
  property_count: 5
  slug: api-gouv-fr-harvest-backend
- name: HarvestItemPage
  property_count: 6
  slug: api-gouv-fr-harvest-item-page
- name: HarvestJobPage
  property_count: 6
  slug: api-gouv-fr-harvest-job-page
- name: HarvestJobPreview
  property_count: 8
  slug: api-gouv-fr-harvest-job-preview
- name: HarvestSourcePage
  property_count: 6
  slug: api-gouv-fr-harvest-source-page
- name: License
  property_count: 7
  slug: api-gouv-fr-license
- name: MembershipRequest
  property_count: 9
  slug: api-gouv-fr-membership-request
- name: MyMetrics
  property_count: 6
  slug: api-gouv-fr-my-metrics
- name: NotificationFollow
  property_count: 3
  slug: api-gouv-fr-notification-follow
- name: NotificationPage
  property_count: 6
  slug: api-gouv-fr-notification-page
- name: NotificationResolved
  property_count: 9
  slug: api-gouv-fr-notification-resolved
- name: NotificationSettingPage
  property_count: 6
  slug: api-gouv-fr-notification-setting-page
- name: OrganizationPage
  property_count: 6
  slug: api-gouv-fr-organization-page
- name: OrganizationSuggestion
  property_count: 6
  slug: api-gouv-fr-organization-suggestion
- name: PendingInvitation
  property_count: 6
  slug: api-gouv-fr-pending-invitation
- name: PostPage
  property_count: 6
  slug: api-gouv-fr-post-page
- name: ReportPage
  property_count: 6
  slug: api-gouv-fr-report-page
- name: Resource
  property_count: 20
  slug: api-gouv-fr-resource
- name: ReusePage
  property_count: 6
  slug: api-gouv-fr-reuse-page
- name: ReuseSuggestion
  property_count: 5
  slug: api-gouv-fr-reuse-suggestion
- name: ReuseTopic
  property_count: 2
  slug: api-gouv-fr-reuse-topic
- name: Task
  property_count: 5
  slug: api-gouv-fr-task
- name: TerritorySuggestion
  property_count: 5
  slug: api-gouv-fr-territory-suggestion
- name: TransferRequest
  property_count: 3
  slug: api-gouv-fr-transfer-request
- name: TransferResponse
  property_count: 2
  slug: api-gouv-fr-transfer-response
- name: Transfer
  property_count: 10
  slug: api-gouv-fr-transfer
- name: UploadedContentImage
  property_count: 1
  slug: api-gouv-fr-uploaded-content-image
- name: UploadedImage
  property_count: 2
  slug: api-gouv-fr-uploaded-image
- name: UserPage
  property_count: 6
  slug: api-gouv-fr-user-page
- name: UserRole
  property_count: 1
  slug: api-gouv-fr-user-role
- name: UserSuggestion
  property_count: 6
  slug: api-gouv-fr-user-suggestion
jsonld:
- class_count: 1
  name: Api Gouv Fr Context
  property_count: 1
  slug: api-gouv-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at guides.data.gouv.fr; 4 tools listed.
  name: Guides de data.gouv.fr MCP Server
  slug: guides-de-data-gouv-fr-mcp-server
- description: Remote MCP server at mcp.data.gouv.fr; 10 tools listed.
  name: data.gouv.fr MCP Server
  slug: data-gouv-fr-mcp-server
modified: '2026-11-25'
name: api.gouv.fr
nav: Providers
network: true
overview: 'api.gouv.fr publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Access Type API, Attestations sociales et fiscales API, Avatars API, and 48 more. Tagged areas include Company, Government, Open Data, France, and Public Sector.


  The api.gouv.fr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  api.gouv.fr''s developer surface includes sandbox, changelog, authentication, documentation, API reference, signup flow, support, and 33 more developer resources.'
plans:
- name: api.gouv.fr Plans Pricing
  plan_count: 0
  slug: api-gouv-fr-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: api.gouv.fr Rate Limits
  slug: api-gouv-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: api.gouv.fr API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 8
  slug: api-gouv-fr-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.76
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 52.9
    discoverability: 80.0
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 2.0
      total: 51
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api-gouv-fr/api-gouv-fr-2026-12-08T192402.png
security:
- kind: authentication
  name: api.gouv.fr Authentication
  slug: api-gouv-fr-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: api.gouv.fr Domain Security
  slug: api-gouv-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: discover-public-apis
  slug: api-gouv-fr-discover-public-apis
  url: https://artifacts.apis.io/api-gouv-fr/skills/api-gouv-fr-discover-public-apis.md
slug: api-gouv-fr
tags:
- Company
- Government
- Open Data
- France
- Public Sector
- API Catalog
- Digital Government
website: https://www.data.gouv.fr/dataservices
---
