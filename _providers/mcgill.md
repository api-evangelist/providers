---
access_model:
  confidence: high
  label: Free · No registration · No developer programme
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - authentication
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: McGill's institutional research repository, running as a tenant on Scholaris. It exposes a DSpace REST (HAL) root at /server/api and a conformant OAI-PMH 2.0 endpoint at /server/oai/request advertisin
  name: eScholarship@McGill on Scholaris (tenant)
  slug: escholarship-scholaris
- description: McGill's research-data collection on Borealis, the Canadian consortial Dataverse repository. The collection, its datasets and its DOIs are McGill's. The Dataverse Native and Search REST APIs that serv
  name: McGill University Dataverse on Borealis (tenant)
  slug: dataverse-borealis
- description: McGill's official course catalogue, published on CourseLeaf. It carries an undocumented but live machine-readable course-detail endpoint — GET /ribbit/index.cgi?page=getcourse.rjs with a space-separat
  name: McGill Course Catalogue on CourseLeaf (tenant)
  slug: coursecatalogue-courseleaf
- baseURL: https://shibboleth.mcgill.ca
  baseurl_source: declared
  description: SAML 2.0 entity metadata published for relying parties and federations.
  name: McGill University Metadata API
  slug: mcgill-metadata-api
- baseURL: https://shibboleth.mcgill.ca
  baseurl_source: declared
  description: SAML 2.0 single sign-on and single logout profile endpoints.
  name: McGill University SSO API
  slug: mcgill-sso-api
- baseURL: https://shibboleth.mcgill.ca
  baseurl_source: declared
  description: Identity provider operational status.
  name: McGill University Status API
  slug: mcgill-status-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/mcgill/capabilities/mcgill-capability-edges.yml
  title: McGill University Business Capability Map
  type: CapabilityMap
  url: capabilities/mcgill-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcgill.ca/
- group: other
  title: ''
  type: IdentityFederation
  url: https://shibboleth.mcgill.ca/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://mcgill.scholaris.ca/
- group: other
  title: ''
  type: OpenData
  url: https://borealisdata.ca/dataverse/mcgill
- group: learn
  title: ''
  type: CourseCatalog
  url: https://coursecatalogue.mcgill.ca/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.mcgill.ca/libraries/
- group: build
  title: ''
  type: AITooling
  url: https://www.mcgill.ca/it/ai
- group: auth
  href: https://artifacts.apis.io/mcgill/authentication/mcgill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcgill-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mcgill/security/mcgill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcgill-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcgill.ca/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcgill.ca/secretariat/repository-university-policies-and-regulations
- group: operate
  title: ''
  type: Support
  url: https://www.mcgill.ca/it/support
- group: company
  title: ''
  type: Blog
  url: https://www.mcgill.ca/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mcgill.ca/newsroom/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/mcgill-university/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/mcgillu
- group: commercial
  href: https://artifacts.apis.io/mcgill/plans/mcgill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcgill-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mcgill/rate-limits/mcgill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mcgill-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mcgill/finops/mcgill-finops.yml
  title: ''
  type: FinOps
  url: finops/mcgill-finops.yml
- group: other
  href: https://artifacts.apis.io/mcgill/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/mcgill/privacy/mcgill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcgill-privacy-policy.yml
created: '2026-06-03'
description: 'McGill University is a public research university in Montreal, Quebec, Canada, and one of Canada''s two U15 institutions in the global top 100. Its programmable footprint is small and must be described honestly: McGill operates no developer portal, publishes no API key programme, and runs no OAuth authorization server. Exactly one machine-readable surface is operated by the institution itself — the Shibboleth SAML 2.0 identity provider at shibboleth.mcgill.ca, whose federation metadata is served unauthenticated at /idp/shibboleth and carries entityID and shibmd:Scope of mcgill.ca. Everything else that looks like a McGill API is a platform McGill is a tenant on: eScholarship@McGill runs on Scholaris (Scholars Portal / OCUL DSpace 7) at mcgill.scholaris.ca, which serves a DSpace REST root and a valid OAI-PMH 2.0 endpoint; the McGill University Dataverse is a collection on Borealis (borealisdata.ca), a consortial host shared with five other institutions in this catalog; the course
  catalogue at coursecatalogue.mcgill.ca is a CourseLeaf instance CNAMEd to mcgill-ca-public.courseleaf.com. Those relationships are real institutional facts and are recorded as tenant surfaces — the data is McGill''s, the contracts are not. Registration, library discovery and HR run on Banner/Minerva, WorldCat and Workday behind authentication with no public interface.'
finops:
- has_sources: true
  method: generated
  name: McGill University Finops
  primary_unit: ''
  service_category: Education
  slug: mcgill-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mcgill.png
layout: provider
modified: '2026-08-30'
name: McGill University
nav: Providers
network: true
overview: 'McGill University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Metadata API, SSO API, Status API, and 3 more. Tagged areas include University, Higher Education, Education, Canada, and Quebec.


  The McGill University catalog on APIs.io includes 1 Spectral governance ruleset.


  McGill University''s developer surface includes authentication, support, engineering blog, and 19 more developer resources.'
plans:
- name: McGill University Plans Pricing
  plan_count: 2
  slug: mcgill-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: McGill University Rate Limits
  slug: mcgill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: McGill University API Rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: mcgill-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 11.4
    contract_quality: 52.4
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcgill/mcgill-2026-06-20T185057.png
security:
- kind: authentication
  name: McGill University Authentication
  slug: mcgill-authentication
  summary_line: saml/none · 2 schemes
- kind: domain-security
  name: McGill University Domain Security
  slug: mcgill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcgill
tags:
- University
- Higher Education
- Education
- Canada
- Quebec
- U15
- Public Research University
- Identity Federation
- Research Repository
- Research Data
- Course Catalog
website: https://www.mcgill.ca/
---
