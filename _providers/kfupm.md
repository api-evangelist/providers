---
access_model:
  confidence: high
  label: Free · No signup, no developer portal
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  - authentication
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 231
  human_in_the_loop: 1
  name: King Fahd University of Petroleum & Minerals Agentic Access
  operation_count: 980
  slug: kfupm-agentic-access
  summary_line: 980 operations · 231 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: KFUPM runs an Elsevier Pure research information system at pure.kfupm.edu.sa and its Pure Web Services REST API is reachable at /ws/api, authenticated with a Pure api-key header. The deployment, the t
  name: KFUPM Elsevier Pure Web Services (tenant deployment)
  slug: pure-tenant
- baseURL: https://sts.kfupm.edu.sa
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated metadata endpoints. All three fetched live 2026-08-30.
  name: King Fahd University of Petroleum & Minerals Discovery API
  slug: kfupm-discovery-api
- baseURL: https://eprints.kfupm.edu.sa/cgi
  baseurl_source: contract
  description: Record-level export in a named format.
  name: King Fahd University of Petroleum & Minerals Export API
  slug: kfupm-export-api
- baseURL: https://eprints.kfupm.edu.sa/cgi/oai2
  baseurl_source: declared
  description: OAI-PMH 2.0 protocol requests. All six verbs verified live 2026-08-30.
  name: King Fahd University of Petroleum & Minerals Oai Pmh API
  slug: kfupm-oai-pmh-api
- baseURL: https://eprints.kfupm.edu.sa/cgi
  baseurl_source: contract
  description: Free-text search with a machine-readable output format.
  name: King Fahd University of Petroleum & Minerals Search API
  slug: kfupm-search-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: OAuth 2.0 / OpenID Connect endpoints as declared by KFUPM's own discovery document.
  name: King Fahd University of Petroleum & Minerals Oauth2 API
  slug: kfupm-oauth2-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The activity API from King Fahd University of Petroleum & Minerals — 39 operation(s) for activity.
  name: King Fahd University of Petroleum & Minerals Activity API
  slug: kfupm-activity-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The application API from King Fahd University of Petroleum & Minerals — 36 operation(s) for application.
  name: King Fahd University of Petroleum & Minerals Application API
  slug: kfupm-application-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The authorCollaboration API from King Fahd University of Petroleum & Minerals — 9 operation(s) for authorcollaboration.
  name: King Fahd University of Petroleum & Minerals Author Collaboration API
  slug: kfupm-authorcollaboration-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The award API from King Fahd University of Petroleum & Minerals — 37 operation(s) for award.
  name: King Fahd University of Petroleum & Minerals Award API
  slug: kfupm-award-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The classificationScheme API from King Fahd University of Petroleum & Minerals — 7 operation(s) for classificationscheme.
  name: King Fahd University of Petroleum & Minerals Classification Scheme API
  slug: kfupm-classificationscheme-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The concept API from King Fahd University of Petroleum & Minerals — 4 operation(s) for concept.
  name: King Fahd University of Petroleum & Minerals Concept API
  slug: kfupm-concept-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The conferenceSeries API from King Fahd University of Petroleum & Minerals — 14 operation(s) for conferenceseries.
  name: King Fahd University of Petroleum & Minerals Conference Series API
  slug: kfupm-conferenceseries-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The contract API from King Fahd University of Petroleum & Minerals — 27 operation(s) for contract.
  name: King Fahd University of Petroleum & Minerals Contract API
  slug: kfupm-contract-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The course API from King Fahd University of Petroleum & Minerals — 27 operation(s) for course.
  name: King Fahd University of Petroleum & Minerals Course API
  slug: kfupm-course-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The dataSet API from King Fahd University of Petroleum & Minerals — 30 operation(s) for dataset.
  name: King Fahd University of Petroleum & Minerals Data Set API
  slug: kfupm-dataset-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The education API from King Fahd University of Petroleum & Minerals — 14 operation(s) for education.
  name: King Fahd University of Petroleum & Minerals Education API
  slug: kfupm-education-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The equipment API from King Fahd University of Petroleum & Minerals — 28 operation(s) for equipment.
  name: King Fahd University of Petroleum & Minerals Equipment API
  slug: kfupm-equipment-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The ethicalReview API from King Fahd University of Petroleum & Minerals — 22 operation(s) for ethicalreview.
  name: King Fahd University of Petroleum & Minerals Ethical Review API
  slug: kfupm-ethicalreview-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The event API from King Fahd University of Petroleum & Minerals — 22 operation(s) for event.
  name: King Fahd University of Petroleum & Minerals Event API
  slug: kfupm-event-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The externalOrganization API from King Fahd University of Petroleum & Minerals — 29 operation(s) for externalorganization.
  name: King Fahd University of Petroleum & Minerals External Organization API
  slug: kfupm-externalorganization-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The externalPerson API from King Fahd University of Petroleum & Minerals — 22 operation(s) for externalperson.
  name: King Fahd University of Petroleum & Minerals External Person API
  slug: kfupm-externalperson-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The fingerprint API from King Fahd University of Petroleum & Minerals — 3 operation(s) for fingerprint.
  name: King Fahd University of Petroleum & Minerals Fingerprint API
  slug: kfupm-fingerprint-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The fundingOpportunity API from King Fahd University of Petroleum & Minerals — 21 operation(s) for fundingopportunity.
  name: King Fahd University of Petroleum & Minerals Funding Opportunity API
  slug: kfupm-fundingopportunity-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The impact API from King Fahd University of Petroleum & Minerals — 31 operation(s) for impact.
  name: King Fahd University of Petroleum & Minerals Impact API
  slug: kfupm-impact-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The journal API from King Fahd University of Petroleum & Minerals — 22 operation(s) for journal.
  name: King Fahd University of Petroleum & Minerals Journal API
  slug: kfupm-journal-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The keywordGroupConfiguration API from King Fahd University of Petroleum & Minerals — 7 operation(s) for keywordgroupconfiguration.
  name: King Fahd University of Petroleum & Minerals Keyword Group Configuration API
  slug: kfupm-keywordgroupconfiguration-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The milestone API from King Fahd University of Petroleum & Minerals — 24 operation(s) for milestone.
  name: King Fahd University of Petroleum & Minerals Milestone API
  slug: kfupm-milestone-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The organization API from King Fahd University of Petroleum & Minerals — 34 operation(s) for organization.
  name: King Fahd University of Petroleum & Minerals Organization API
  slug: kfupm-organization-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The person API from King Fahd University of Petroleum & Minerals — 58 operation(s) for person.
  name: King Fahd University of Petroleum & Minerals Person API
  slug: kfupm-person-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The personExpertise API from King Fahd University of Petroleum & Minerals — 7 operation(s) for personexpertise.
  name: King Fahd University of Petroleum & Minerals Person Expertise API
  slug: kfupm-personexpertise-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The pressMedia API from King Fahd University of Petroleum & Minerals — 24 operation(s) for pressmedia.
  name: King Fahd University of Petroleum & Minerals Press Media API
  slug: kfupm-pressmedia-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The prize API from King Fahd University of Petroleum & Minerals — 29 operation(s) for prize.
  name: King Fahd University of Petroleum & Minerals Prize API
  slug: kfupm-prize-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The project API from King Fahd University of Petroleum & Minerals — 33 operation(s) for project.
  name: King Fahd University of Petroleum & Minerals Project API
  slug: kfupm-project-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The publisher API from King Fahd University of Petroleum & Minerals — 18 operation(s) for publisher.
  name: King Fahd University of Petroleum & Minerals Publisher API
  slug: kfupm-publisher-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The researchOutput API from King Fahd University of Petroleum & Minerals — 67 operation(s) for researchoutput.
  name: King Fahd University of Petroleum & Minerals Research Output API
  slug: kfupm-researchoutput-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The role API from King Fahd University of Petroleum & Minerals — 2 operation(s) for role.
  name: King Fahd University of Petroleum & Minerals Role API
  slug: kfupm-role-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The semester API from King Fahd University of Petroleum & Minerals — 8 operation(s) for semester.
  name: King Fahd University of Petroleum & Minerals Semester API
  slug: kfupm-semester-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The specialization API from King Fahd University of Petroleum & Minerals — 8 operation(s) for specialization.
  name: King Fahd University of Petroleum & Minerals Specialization API
  slug: kfupm-specialization-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The studentProject API from King Fahd University of Petroleum & Minerals — 26 operation(s) for studentproject.
  name: King Fahd University of Petroleum & Minerals Student Project API
  slug: kfupm-studentproject-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The studentThesis API from King Fahd University of Petroleum & Minerals — 26 operation(s) for studentthesis.
  name: King Fahd University of Petroleum & Minerals Student Thesis API
  slug: kfupm-studentthesis-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The thesaurus API from King Fahd University of Petroleum & Minerals — 5 operation(s) for thesaurus.
  name: King Fahd University of Petroleum & Minerals Thesaurus API
  slug: kfupm-thesaurus-api
- baseURL: https://pure.kfupm.edu.sa/ws/api
  baseurl_source: declared
  description: The user API from King Fahd University of Petroleum & Minerals — 7 operation(s) for user.
  name: King Fahd University of Petroleum & Minerals User API
  slug: kfupm-user-api
artifact_total: 166
common:
- group: agent
  href: https://artifacts.apis.io/kfupm/agentic-access/kfupm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kfupm-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kfupm/rules/kfupm-rules.yml
  title: ''
  type: Spectral
  url: rules/kfupm-rules.yml
- group: design
  href: https://artifacts.apis.io/kfupm/json-ld/kfupm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kfupm-context.jsonld
- group: agent
  href: https://artifacts.apis.io/kfupm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kfupm/data-model/kfupm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kfupm-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kfupm/scopes/kfupm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kfupm-scopes.yml
- group: design
  href: https://artifacts.apis.io/kfupm/errors/kfupm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kfupm-problem-types.yml
- group: other
  href: https://artifacts.apis.io/kfupm/overlays/kfupm-oauth2-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kfupm-oauth2-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kfupm/hosts/kfupm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kfupm-hosts.yml
- group: build
  href: https://artifacts.apis.io/kfupm/integrations/kfupm-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kfupm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kfupm/vendors/kfupm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kfupm-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kfupm.edu.sa/about-us/discover/news
- group: start
  title: ''
  type: Login
  url: https://community.kfupm.edu.sa/Account/Login
- group: other
  title: ''
  type: Leadership
  url: https://www.kfupm.edu.sa/about-us/our-story/leadership
- group: other
  href: https://artifacts.apis.io/kfupm/capabilities/kfupm-capability-edges.yml
  title: King Fahd University of Petroleum & Minerals Business Capability Map
  type: CapabilityMap
  url: capabilities/kfupm-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.kfupm.edu.sa/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kfupm.edu.sa/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kfupm.edu.sa/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://news.kfupm.edu.sa/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/kfupm/
- group: other
  title: KFUPM SAML 2.0 identity provider metadata (eduGAIN via MAEEN)
  type: IdentityFederation
  url: https://sts.kfupm.edu.sa/FederationMetadata/2007-06/FederationMetadata.xml
- group: other
  title: KFUPM ePrints — self-hosted EPrints 3.4.1 institutional repository
  type: ResearchRepository
  url: https://eprints.kfupm.edu.sa/
- group: start
  title: KFUPM Research Portal — Elsevier Pure tenant
  type: ResearchPortal
  url: https://pure.kfupm.edu.sa/
- group: learn
  title: KFUPM course offering — institution-operated, HTML form POST only, no machine-readable format
  type: CourseCatalog
  url: https://registrar.kfupm.edu.sa/courses-classes/course-offering1/
- group: build
  title: KFUPM Library web — reachable (200). No documented public API or discovery endpoint found. The library.kfupm.edu.sa host is live but returns 403 behind a Cloudflare bot challenge.
  type: LibraryCatalog
  url: https://library-web.kfupm.edu.sa/
- group: build
  title: KFUPM AI+X — institutional AI programme, including ChatGPT Edu deployment
  type: AITooling
  url: https://www.kfupm.edu.sa/about-us/discover/ai-x
- group: build
  title: KFUPM Open Source Club — student-run, 2 public repositories
  type: GitHubOrganization
  url: https://github.com/KFUPM-OSC
- group: auth
  href: https://artifacts.apis.io/kfupm/authentication/kfupm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kfupm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kfupm/scopes/kfupm-scopes.yml
  title: ''
  type: Scopes
  url: scopes/kfupm-scopes.yml
- group: design
  href: https://artifacts.apis.io/kfupm/conformance/kfupm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kfupm-conformance.yml
- group: design
  href: https://artifacts.apis.io/kfupm/errors/kfupm-errors.yml
  title: ''
  type: Errors
  url: errors/kfupm-errors.yml
- group: design
  href: https://artifacts.apis.io/kfupm/lifecycle/kfupm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kfupm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kfupm/vocabulary/kfupm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kfupm-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/kfupm/security/kfupm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kfupm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kfupm/plans/kfupm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kfupm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kfupm/rate-limits/kfupm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kfupm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kfupm/finops/kfupm-finops.yml
  title: ''
  type: FinOps
  url: finops/kfupm-finops.yml
- group: other
  href: https://artifacts.apis.io/kfupm/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/kfupm/terms/kfupm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kfupm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kfupm/privacy/kfupm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kfupm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kfupm/eligibility/kfupm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kfupm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kfupm/ai-preferences/kfupm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kfupm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kfupm/data-license/kfupm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kfupm-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: All probed spec URLs returned HTML 404 pages, no OpenAPI/AsyncAPI/GraphQL documents were available.
  evidence:
  - status: 404
    url: https://www.kfupm.edu.sa/openapi.json
  - status: 404
    url: https://pure.kfupm.edu.sa/openapi.json
  - status: 404
    url: https://sts.kfupm.edu.sa/openapi.json
  - status: 404
    url: https://eprints.kfupm.edu.sa/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'King Fahd University of Petroleum & Minerals (KFUPM) is a public research university in Dhahran, Saudi Arabia. Its programmable footprint is small, and most of what previously appeared in this profile was not its own: 37 OpenAPI definitions attributed to KFUPM here were the Elsevier Pure Web Services contract (info.title "Pure API", contact pure-support@elsevier.com, version 5.35.3-4) served from the university''s Pure tenant at pure.kfupm.edu.sa. That contract is Elsevier''s and has been removed; the tenant relationship is recorded instead. What KFUPM genuinely operates is three surfaces on its own infrastructure. Its identity provider at sts.kfupm.edu.sa publishes signed SAML 2.0 federation metadata and an OpenID Connect discovery document, and is registered in eduGAIN through MAEEN, the Saudi identity federation, with scope kfupm.edu.sa — an institution-operated machine-readable surface by definition. The KFUPM ePrints repository (EPrints 3.4.1) serves a live, unauthenticated
  OAI-PMH 2.0 harvesting interface with six working verbs and six metadata formats, plus record-level and search-level JSON export whose record model carries a KFUPM-local `arabic_abstract` field. The registrar publishes a live course offering system, but it answers only an HTML form POST and returns no machine-readable format. There is no central developer portal, no API documentation, no changelog, no status page, no robots.txt, no sitemap and no llms.txt on the university''s own domain. The library discovery surface sits behind a Cloudflare bot challenge. KFUPM does not publish an OpenAPI for anything it operates; the three descriptions in this repo were derived by probing the live endpoints.'
examples:
- key_count: 2
  name: King Fahd University of Petroleum & Minerals Sts Openid Configuration
  slug: kfupm-sts-openid-configuration
finops:
- has_sources: true
  method: derived
  name: King Fahd University of Petroleum & Minerals Finops
  primary_unit: ''
  service_category: Education
  slug: kfupm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kfupm.png
json_schemas:
- name: ActivitiesQuery
  property_count: 6
  slug: kfupm-activities-query
- name: Activity
  property_count: 39
  slug: kfupm-activity
- name: APIStringListResult
  property_count: 2
  slug: kfupm-apistring-list-result
- name: APIStringToStringListMapResult
  property_count: 2
  slug: kfupm-apistring-to-string-list-map-result
- name: ApplicationBudget
  property_count: 3
  slug: kfupm-application-budget
- name: ApplicationCluster
  property_count: 16
  slug: kfupm-application-cluster
- name: Application
  property_count: 40
  slug: kfupm-application
- name: AssignableRole
  property_count: 3
  slug: kfupm-assignable-role
- name: AuthorCollaborationListResult
  property_count: 3
  slug: kfupm-author-collaboration-list-result
- name: AuthorCollaborationQuery
  property_count: 6
  slug: kfupm-author-collaboration-query
- name: AuthorCollaboration
  property_count: 16
  slug: kfupm-author-collaboration
- name: AwardBudget
  property_count: 3
  slug: kfupm-award-budget
- name: AwardCluster
  property_count: 14
  slug: kfupm-award-cluster
- name: Award
  property_count: 43
  slug: kfupm-award
- name: ClassificationRefList
  property_count: 1
  slug: kfupm-classification-ref-list
- name: ClassificationSchemeList
  property_count: 3
  slug: kfupm-classification-scheme-list
- name: ClassificationScheme
  property_count: 17
  slug: kfupm-classification-scheme
- name: ConceptListResult
  property_count: 3
  slug: kfupm-concept-list-result
- name: ConceptQuery
  property_count: 6
  slug: kfupm-concept-query
- name: Concept
  property_count: 18
  slug: kfupm-concept
- name: ConferenceSeriesListResult
  property_count: 3
  slug: kfupm-conference-series-list-result
- name: ConferenceSeriesQuery
  property_count: 6
  slug: kfupm-conference-series-query
- name: Conference_series
  property_count: 18
  slug: kfupm-conference-series
- name: ContentRefListResult
  property_count: 1
  slug: kfupm-content-ref-list-result
- name: ContractListResult
  property_count: 3
  slug: kfupm-contract-list-result
- name: ContractQuery
  property_count: 6
  slug: kfupm-contract-query
- name: Contract
  property_count: 36
  slug: kfupm-contract
- name: CourseListResult
  property_count: 3
  slug: kfupm-course-list-result
- name: Course
  property_count: 35
  slug: kfupm-course
- name: CoursesQuery
  property_count: 6
  slug: kfupm-courses-query
- name: DataSetListResult
  property_count: 3
  slug: kfupm-data-set-list-result
- name: DataSet
  property_count: 52
  slug: kfupm-data-set
- name: DataSetsQuery
  property_count: 6
  slug: kfupm-data-sets-query
- name: DisciplinesAssociationListResult
  property_count: 3
  slug: kfupm-disciplines-association-list-result
- name: DisciplinesAssociation
  property_count: 3
  slug: kfupm-disciplines-association
- name: EducationListResult
  property_count: 3
  slug: kfupm-education-list-result
- name: EducationQuery
  property_count: 6
  slug: kfupm-education-query
- name: Education
  property_count: 27
  slug: kfupm-education
- name: KFUPM ePrints Record
  property_count: 0
  slug: kfupm-eprints-record
- name: EquipmentListResult
  property_count: 3
  slug: kfupm-equipment-list-result
- name: EquipmentQuery
  property_count: 6
  slug: kfupm-equipment-query
- name: Equipment
  property_count: 42
  slug: kfupm-equipment
- name: EthicalReviewListResult
  property_count: 3
  slug: kfupm-ethical-review-list-result
- name: EthicalReviewQuery
  property_count: 6
  slug: kfupm-ethical-review-query
- name: EthicalReview
  property_count: 28
  slug: kfupm-ethical-review
- name: Event
  property_count: 31
  slug: kfupm-event
- name: EventsQuery
  property_count: 6
  slug: kfupm-events-query
- name: ExternalOrganizationListResult
  property_count: 3
  slug: kfupm-external-organization-list-result
- name: ExternalOrganization
  property_count: 34
  slug: kfupm-external-organization
- name: ExternalOrganizationsQuery
  property_count: 6
  slug: kfupm-external-organizations-query
- name: ExternalPerson
  property_count: 22
  slug: kfupm-external-person
- name: ExternalPersonsQuery
  property_count: 6
  slug: kfupm-external-persons-query
- name: FingerprintListResult
  property_count: 3
  slug: kfupm-fingerprint-list-result
- name: FingerprintQuery
  property_count: 6
  slug: kfupm-fingerprint-query
- name: Fingerprint
  property_count: 13
  slug: kfupm-fingerprint
- name: FundingOpportunitiesQuery
  property_count: 6
  slug: kfupm-funding-opportunities-query
- name: FundingOpportunityListResult
  property_count: 3
  slug: kfupm-funding-opportunity-list-result
- name: FundingOpportunity
  property_count: 47
  slug: kfupm-funding-opportunity
- name: HighlightedContent
  property_count: 13
  slug: kfupm-highlighted-content
- name: ImpactQuery
  property_count: 6
  slug: kfupm-impact-query
- name: Impact
  property_count: 41
  slug: kfupm-impact
- name: Journal
  property_count: 25
  slug: kfupm-journal
- name: KeywordGroupConfigurationList
  property_count: 3
  slug: kfupm-keyword-group-configuration-list
- name: KeywordGroupConfiguration
  property_count: 28
  slug: kfupm-keyword-group-configuration
- name: LocalesList
  property_count: 1
  slug: kfupm-locales-list
- name: MetricCollection
  property_count: 3
  slug: kfupm-metric-collection
- name: MilestoneListResult
  property_count: 3
  slug: kfupm-milestone-list-result
- name: MilestoneQuery
  property_count: 8
  slug: kfupm-milestone-query
- name: Milestone
  property_count: 31
  slug: kfupm-milestone
- name: NoteListResult
  property_count: 3
  slug: kfupm-note-list-result
- name: Note
  property_count: 3
  slug: kfupm-note
- name: OrderingsList
  property_count: 1
  slug: kfupm-orderings-list
- name: Organization
  property_count: 31
  slug: kfupm-organization
- name: OrganizationsQuery
  property_count: 6
  slug: kfupm-organizations-query
- name: PersonExpertiseListResult
  property_count: 3
  slug: kfupm-person-expertise-list-result
- name: PersonExpertiseQuery
  property_count: 6
  slug: kfupm-person-expertise-query
- name: PersonExpertise
  property_count: 18
  slug: kfupm-person-expertise
- name: Person
  property_count: 51
  slug: kfupm-person
- name: PressMediaListResult
  property_count: 3
  slug: kfupm-press-media-list-result
- name: PressMediaQuery
  property_count: 6
  slug: kfupm-press-media-query
- name: PressMedia
  property_count: 33
  slug: kfupm-press-media
- name: Prize
  property_count: 40
  slug: kfupm-prize
- name: PrizesQuery
  property_count: 6
  slug: kfupm-prizes-query
- name: Project
  property_count: 47
  slug: kfupm-project
- name: ProjectsQuery
  property_count: 6
  slug: kfupm-projects-query
- name: Publisher
  property_count: 18
  slug: kfupm-publisher
- name: PublishersQuery
  property_count: 6
  slug: kfupm-publishers-query
- name: ResearchOutput
  property_count: 53
  slug: kfupm-research-output
- name: ResearchOutputsQuery
  property_count: 6
  slug: kfupm-research-outputs-query
- name: SemesterListResult
  property_count: 3
  slug: kfupm-semester-list-result
- name: SemesterQuery
  property_count: 6
  slug: kfupm-semester-query
- name: Semester
  property_count: 16
  slug: kfupm-semester
- name: SpecializationListResult
  property_count: 3
  slug: kfupm-specialization-list-result
- name: SpecializationQuery
  property_count: 6
  slug: kfupm-specialization-query
- name: Specialization
  property_count: 15
  slug: kfupm-specialization
- name: StudentProjectListResult
  property_count: 3
  slug: kfupm-student-project-list-result
- name: StudentProjectQuery
  property_count: 6
  slug: kfupm-student-project-query
- name: StudentProject
  property_count: 44
  slug: kfupm-student-project
- name: StudentThesesQuery
  property_count: 6
  slug: kfupm-student-theses-query
- name: StudentThesisListResult
  property_count: 3
  slug: kfupm-student-thesis-list-result
- name: StudentThesis
  property_count: 45
  slug: kfupm-student-thesis
- name: ThesaurusListResult
  property_count: 3
  slug: kfupm-thesaurus-list-result
- name: ThesaurusQuery
  property_count: 6
  slug: kfupm-thesaurus-query
- name: Thesaurus
  property_count: 17
  slug: kfupm-thesaurus
- name: UserListResult
  property_count: 3
  slug: kfupm-user-list-result
- name: UserRoles
  property_count: 3
  slug: kfupm-user-roles
- name: User
  property_count: 18
  slug: kfupm-user
- name: WorkflowListResult
  property_count: 1
  slug: kfupm-workflow-list-result
jsonld:
- class_count: 120
  name: Kfupm Context
  property_count: 247
  slug: kfupm-context
layout: provider
modified: '2026-08-30'
name: King Fahd University of Petroleum & Minerals
nav: Providers
network: true
overview: 'King Fahd University of Petroleum & Minerals publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Discovery API, Export API, Oai Pmh API, and 40 more. Tagged areas include University, Higher Education, Education, Research, and Saudi Arabia.


  The King Fahd University of Petroleum & Minerals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  King Fahd University of Petroleum & Minerals'' developer surface includes engineering blog, authentication, and 41 more developer resources.'
plans:
- name: King Fahd University of Petroleum & Minerals Plans Pricing
  plan_count: 2
  slug: kfupm-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: King Fahd University of Petroleum & Minerals Rate Limits
  slug: kfupm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: King Fahd University of Petroleum & Minerals API Rules
  rule_count: 64
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 22
  slug: kfupm-rules
scopes:
- name: King Fahd University of Petroleum & Minerals Scopes
  scope_count: 9
  slug: kfupm-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.4
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.12
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 11.9
      derived: 0
      marker_coverage: 88.1
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kfupm/kfupm-2026-06-20T184024.png
security:
- kind: authentication
  name: King Fahd University of Petroleum & Minerals Authentication
  slug: kfupm-authentication
  summary_line: openIdConnect/oauth2/saml2/apiKey/none · 4 schemes
- kind: domain-security
  name: King Fahd University of Petroleum & Minerals Domain Security
  slug: kfupm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: kfupm-create-activity
  slug: kfupm-create-activity
  url: https://artifacts.apis.io/kfupm/skills/kfupm-create-activity.md
- name: kfupm-create-and-list-persons
  slug: kfupm-create-and-list-persons
  url: https://artifacts.apis.io/kfupm/skills/kfupm-create-and-list-persons.md
- name: kfupm-create-and-retrieve-contract
  slug: kfupm-create-and-retrieve-contract
  url: https://artifacts.apis.io/kfupm/skills/kfupm-create-and-retrieve-contract.md
- name: kfupm-create-application
  slug: kfupm-create-application
  url: https://artifacts.apis.io/kfupm/skills/kfupm-create-application.md
- name: kfupm-organization-create-with-types
  slug: kfupm-organization-create-with-types
  url: https://artifacts.apis.io/kfupm/skills/kfupm-organization-create-with-types.md
slug: kfupm
tags:
- University
- Higher Education
- Education
- Research
- Saudi Arabia
- Middle East
- Identity Federation
- Research Repository
- Open Access
- OAI-PMH
- Theses
- Course Catalog
website: https://www.kfupm.edu.sa/
---
