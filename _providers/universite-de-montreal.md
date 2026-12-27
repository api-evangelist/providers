---
access_model:
  confidence: high
  label: Free · open · no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Université de Montréal Agentic Access
  operation_count: 18
  slug: universite-de-montreal-agentic-access
  summary_line: 18 operations
api_count: 9
apis:
- description: 'Université de Montréal''s campus single sign-on, published as machine-readable SAML 2.0 entity metadata. The document declares an IDPSSODescriptor supporting SAML 2.0, SAML 1.1 and the legacy urn:mace:'
  name: UdeM Shibboleth Identity Provider (SAML metadata)
  provenance: unpublished
  slug: shibboleth-idp
- description: OAI-PMH 2.0 harvesting interface for PAPYRUS, Université de Montréal's institutional repository of open-access theses, dissertations and scholarly output. Identify returns repositoryName "PAPYRUS - Dé
  name: PAPYRUS OAI-PMH Endpoint (institutional repository)
  slug: papyrus-oai
- description: 'The DSpace 8 REST API behind PAPYRUS, answering anonymously at the HAL root and advertising the repository''s entry points as application/hal+json. Reads are open; deposit and restricted items require '
  name: PAPYRUS DSpace REST API (HAL)
  slug: papyrus-dspace-rest
- description: Université de Montréal's research-data collection inside Borealis, the Canadian national Dataverse. 452 UdeM datasets, each carrying a DataCite DOI under the 10.5683 prefix, plus 20-odd sub-collection
  name: Borealis Dataverse — Université de Montréal collection
  slug: borealis-dataverse
- description: Library discovery for the Université de Montréal libraries, delivered on OCLC WorldCat Discovery. Recorded as the institution's library-catalogue surface and explicitly as a tenancy. OCLC's WorldCat S
  name: WorldCat Discovery — Université de Montréal
  slug: worldcat-discovery
- baseURL: https://www.recherche.umontreal.ca/vitrine/rest/api/1.8/umontreal
  baseurl_source: declared
  conformant_ops: 0
  description: Persistent identifier (idsadvr) lookup for individuals and research units.
  name: Université de Montréal Identifiants API
  slug: universite-de-montreal-identifiants-api
- baseURL: https://www.recherche.umontreal.ca/vitrine/rest/api/1.8/umontreal
  baseurl_source: declared
  conformant_ops: 0
  description: Full record retrieval by persistent identifier.
  name: Université de Montréal Informations API
  slug: universite-de-montreal-informations-api
- baseURL: https://www.recherche.umontreal.ca/vitrine/rest/api/1.8/umontreal
  baseurl_source: declared
  conformant_ops: 2
  description: SOLR-backed search across the Vitrine-Recherche showcases.
  name: Université de Montréal Recherche API
  slug: universite-de-montreal-recherche-api
- baseURL: https://www.recherche.umontreal.ca/vitrine/rest/api/1.8/umontreal
  baseurl_source: declared
  conformant_ops: 9
  description: Controlled reference values used to filter the identifier services.
  name: Université de Montréal Ressources API
  slug: universite-de-montreal-ressources-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/universite-de-montreal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/universite-de-montreal/agentic-access/universite-de-montreal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/universite-de-montreal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/rules/universite-de-montreal-sadvr-rules.yml
  title: ''
  type: Spectral
  url: rules/universite-de-montreal-sadvr-rules.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/rules/universite-de-montreal-rules.yml
  title: ''
  type: Spectral
  url: rules/universite-de-montreal-rules.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/vocabulary/universite-de-montreal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/universite-de-montreal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/data-model/universite-de-montreal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/universite-de-montreal-data-model.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/errors/universite-de-montreal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/universite-de-montreal-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/universite-de-montreal/llms/universite-de-montreal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/universite-de-montreal-llms.txt
- group: other
  href: https://artifacts.apis.io/universite-de-montreal/hosts/universite-de-montreal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/universite-de-montreal-hosts.yml
- group: build
  href: https://artifacts.apis.io/universite-de-montreal/integrations/universite-de-montreal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/universite-de-montreal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/universite-de-montreal/vendors/universite-de-montreal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/universite-de-montreal-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.umontreal.ca/en/you-are/media/
- group: company
  title: ''
  type: Website
  url: https://www.umontreal.ca/en/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.umontreal.ca/spaces/DOC/pages/294781211/API+REST+%E2%80%93+Description+technique
- group: docs
  title: ''
  type: APIReference
  url: https://wiki.umontreal.ca/spaces/DOC/overview
- group: other
  title: ''
  type: IdentityFederation
  url: https://shibboleth.umontreal.ca/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://umontreal.scholaris.ca/
- group: other
  title: ''
  type: ResearchData
  url: https://borealisdata.ca/dataverse/montreal
- group: build
  title: ''
  type: LibraryCatalog
  url: https://umontreal.on.worldcat.org/discovery
- group: learn
  title: ''
  type: CourseCatalog
  url: https://admission.umontreal.ca/repertoire-des-cours/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.umontreal.ca/intelligenceartificielle/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bibudem
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vie-privee.umontreal.ca/conditions-dutilisation/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vie-privee.umontreal.ca/confidentialite/
- group: company
  title: ''
  type: Blog
  url: https://nouvelles.umontreal.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/universite-de-montreal/
- group: auth
  href: https://artifacts.apis.io/universite-de-montreal/authentication/universite-de-montreal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/universite-de-montreal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/universite-de-montreal/scopes/universite-de-montreal-scopes.yml
  title: ''
  type: Scopes
  url: scopes/universite-de-montreal-scopes.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/errors/universite-de-montreal-errors.yml
  title: ''
  type: Errors
  url: errors/universite-de-montreal-errors.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/conformance/universite-de-montreal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/universite-de-montreal-conformance.yml
- group: design
  href: https://artifacts.apis.io/universite-de-montreal/lifecycle/universite-de-montreal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/universite-de-montreal-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/universite-de-montreal/security/universite-de-montreal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universite-de-montreal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/universite-de-montreal/plans/universite-de-montreal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/universite-de-montreal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/universite-de-montreal/rate-limits/universite-de-montreal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/universite-de-montreal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/universite-de-montreal/finops/universite-de-montreal-finops.yml
  title: ''
  type: FinOps
  url: finops/universite-de-montreal-finops.yml
- group: other
  href: https://artifacts.apis.io/universite-de-montreal/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/universite-de-montreal/terms/universite-de-montreal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/universite-de-montreal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/universite-de-montreal/privacy/universite-de-montreal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/universite-de-montreal-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/universite-de-montreal/data-license/universite-de-montreal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/universite-de-montreal-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: API documentation is only served as Confluence HTML pages without downloadable OpenAPI/AsyncAPI specs.
  evidence:
  - status: 200
    url: https://wiki.umontreal.ca/spaces/DOC/pages/294781211/API%20REST%20%E2%80%93%20Description%20technique
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-03'
description: Université de Montréal (UdeM) is Québec's largest French-language public research university and, with its two affiliated schools, the second-largest research complex in Canada. Its programmable footprint is small, real, and almost entirely research-facing — and it is important to say plainly what UdeM does and does not operate, because this profile previously claimed 36 APIs it does not have. UdeM genuinely operates two machine-readable surfaces. The first is the SADVR REST API (Service d'accès aux données de la Vitrine-Recherche), built in-house by the Centre d'expertise numérique pour la recherche and serving UdeM's faculties, departments, job titles, programmes, disciplines, research-expertise keywords and its own persistent identifiers (idsadvr) for 3,516 indexed researchers and 429 research units — read-only, keyless, French-first, documented on the institution's own wiki, and confirmed live on 2026-08-30. The second is UdeM's Shibboleth Identity Provider, which publishes
  SAML 2.0 entity metadata under the institution's own domain; it is institution-operated by definition and is the kind of surface this cohort systematically fails to catalogue. Everything else in UdeM's footprint is a tenancy. PAPYRUS, the institutional repository, moved to Scholaris, the CRKN-hosted national DSpace service, so its OAI-PMH and DSpace REST contracts are DSpace's. UdeM's research data lives in a collection on Borealis, the shared Canadian Dataverse operated by Scholars Portal, so that contract is Dataverse's. Library discovery runs on OCLC WorldCat, and the LMS is Moodle. The data in all four is UdeM's; the engineering is not. There is no central developer portal, no self-service credential, no OAuth authorization server and no published status page. api.umontreal.ca resolves and answers, but returns HTTP 400 with an empty body on every anonymous path and is documented nowhere — an internal gateway, not a public API.
examples:
- key_count: 9
  name: Université de Montréal Sadvr Ressource Domaineetude Example
  slug: universite-de-montreal-sadvr-ressource-domaineetude-example
- key_count: 9
  name: Université de Montréal Sadvr Ressource Faculte Example
  slug: universite-de-montreal-sadvr-ressource-faculte-example
- key_count: 9
  name: Université de Montréal Sadvr Ressource Langue Example
  slug: universite-de-montreal-sadvr-ressource-langue-example
- key_count: 9
  name: Université de Montréal Sadvr Ressource Typeuniterech Example
  slug: universite-de-montreal-sadvr-ressource-typeuniterech-example
finops:
- has_sources: true
  method: generated
  name: Université de Montréal Finops
  primary_unit: ''
  service_category: Education
  slug: universite-de-montreal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/universite-de-montreal.png
json_schemas:
- name: SADVR Reference Resource Envelope
  property_count: 1
  slug: universite-de-montreal-sadvr-ressource
- name: SADVR Research Unit (unité de recherche)
  property_count: 10
  slug: universite-de-montreal-sadvr-uniterech
jsonld:
- class_count: 15
  name: Universite De Montreal Context
  property_count: 23
  slug: universite-de-montreal-context
layout: provider
modified: '2026-08-30'
name: Université de Montréal
nav: Providers
network: true
overview: 'Université de Montréal is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Identifiants API, Informations API, Recherche API, and 5 more. Tagged areas include University, Higher Education, Education, Canada, and Québec.


  The Université de Montréal catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Université de Montréal''s developer surface includes documentation, API reference, engineering blog, authentication, and 35 more developer resources.'
plans:
- name: Université de Montréal Plans Pricing
  plan_count: 2
  slug: universite-de-montreal-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Université de Montréal Rate Limits
  slug: universite-de-montreal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Université de Montréal API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: universite-de-montreal-rules
- authorship: derived
  effective_rule_count: 15
  extends: []
  name: Université de Montréal — sadvr rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 6
  slug: universite-de-montreal-sadvr-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 18.4
      score: 19.0
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.47
  coverage:
    artifact_dirs: 36
    catalog_earned: 61.5
    catalog_earned_first_party: 0.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 45.5
    contract_quality: 29.9
    developer_ergonomics: 32.0
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/universite-de-montreal/universite-de-montreal-2026-06-20T200115.png
security:
- kind: authentication
  name: Université de Montréal Authentication
  slug: universite-de-montreal-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Université de Montréal Domain Security
  slug: universite-de-montreal-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 1
skills:
- name: find-individu-identifiers
  slug: universite-de-montreal-find-individu
  url: https://artifacts.apis.io/universite-de-montreal/skills/universite-de-montreal-find-individu.md
slug: universite-de-montreal
tags:
- University
- Higher Education
- Education
- Canada
- Québec
- French Language
- U15
- Public Research University
- Research
- Research Data
- Research Expertise
- Identity Federation
- Institutional Repository
- Library
- Open Access
- OAI-PMH
- Shibboleth
- SAML
website: https://www.umontreal.ca/en/
---
