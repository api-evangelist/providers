---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Queen's runs its own Shibboleth Identity Provider and publishes SAML 2.0 IdP metadata as application/xml at a stable, unauthenticated URL on its own registrable domain. The EntityDescriptor carries en
  name: Queen's University Shibboleth Identity Provider (SAML 2.0 Metadata)
  slug: identity-federation
- description: QSpace is Queen's open-access institutional repository for theses, dissertations and scholarship. The repository identity is unambiguously Queen's — the DSpace REST root reports dspaceName "Queens Uni
  name: QSpace — Queen's University Institutional Repository (DSpace on Scholaris)
  slug: qspace-scholaris
- description: The Queen's University Dataverse Collection is Queen's multidisciplinary research-data repository — collection alias "queens", id 41133, affiliation "Queen's University", holding 815 datasets with Dat
  name: Queen's University Dataverse Collection (Borealis)
  slug: borealis-queens-dataverse
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.queensu.ca/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.queensu.ca/llms.txt
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.queensu.ca/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://queensu.scholaris.ca/
- group: other
  title: ''
  type: OpenData
  url: https://borealisdata.ca/dataverse/queens
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ocul-qu.primo.exlibrisgroup.com/discovery/search?vid=01OCUL_QU:QU_DEFAULT
- group: learn
  title: ''
  type: CourseCatalog
  url: https://qmulus.io/
- group: other
  title: ''
  type: ResearchComputing
  url: https://cac.queensu.ca/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.queensu.ca/ai/strategic-framework/guiding-principles-responsible-use
- group: build
  title: ''
  type: AITooling
  url: https://www.queensu.ca/ai/applications
- group: build
  title: ''
  type: Library
  url: https://library.queensu.ca/
- group: operate
  title: ''
  type: Support
  url: https://www.queensu.ca/its/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.queensu.ca/accessandprivacy/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/queens-qmulus
- group: company
  title: ''
  type: Blog
  url: https://www.queensu.ca/gazette/rss.xml
- group: design
  href: https://artifacts.apis.io/queens-university-at-kingston/conformance/queens-university-at-kingston-conformance.yml
  title: ''
  type: Conformance
  url: conformance/queens-university-at-kingston-conformance.yml
- group: auth
  href: https://artifacts.apis.io/queens-university-at-kingston/authentication/queens-university-at-kingston-authentication.yml
  title: ''
  type: Authentication
  url: authentication/queens-university-at-kingston-authentication.yml
- group: auth
  href: https://artifacts.apis.io/queens-university-at-kingston/security/queens-university-at-kingston-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/queens-university-at-kingston-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/queens-university-at-kingston/plans/queens-university-at-kingston-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/queens-university-at-kingston-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/queens-university-at-kingston/rate-limits/queens-university-at-kingston-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/queens-university-at-kingston-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/queens-university-at-kingston/finops/queens-university-at-kingston-finops.yml
  title: ''
  type: FinOps
  url: finops/queens-university-at-kingston-finops.yml
- group: other
  href: https://artifacts.apis.io/queens-university-at-kingston/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  href: https://artifacts.apis.io/queens-university-at-kingston/ai-preferences/queens-university-at-kingston-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/queens-university-at-kingston-ai-preferences.yml
coverage:
  detail: 'Queen''s operates no public API of its own. Every callable surface reachable under its name is a tenant deployment on a shared Ontario or Canadian platform: QSpace runs as DSpace 8.4 on Scholaris (OCUL / Scholars Portal) after qspace.library.queensu.ca was redirected to queensu.scholaris.ca, and the Queen''s University Dataverse Collection runs inside Borealis (Scholars Portal). Library discovery is Ex Libris Primo on the OCUL shared instance. Two surfaces ARE genuinely Queen''s own and are recorded as such: the Shibboleth / SAML 2.0 IdP metadata at login.queensu.ca, and a substantive authored llms.txt at www.queensu.ca. The one previously catalogued open-data API, the student-built Qmulus project, is dead — api.qmulus.io and manage.qmulus.io return NXDOMAIN and its GitHub org has not been pushed to since January 2023 — so its landing page is kept only as a CourseCatalog pointer and it is no longer listed as an API. No institution-operated OpenAPI exists, and none was generated;
    36 previously stored specs were the Dataverse product''s contract and were removed with everything derived from them.'
  evidence:
  - status: 200
    url: https://login.queensu.ca/idp/shibboleth
  - status: 200
    url: https://www.queensu.ca/llms.txt
  - status: 301
    url: https://qspace.library.queensu.ca/server/api
  - status: 200
    url: https://queensu.scholaris.ca/server/api
  - status: 200
    url: https://queensu.scholaris.ca/server/oai/request?verb=Identify
  - status: 200
    url: https://borealisdata.ca/api/dataverses/queens
  - status: 0
    url: https://api.qmulus.io/v1
  - status: 0
    url: https://manage.qmulus.io/token
  - status: 0
    url: https://api.queensu.ca/
  - status: 0
    url: https://developer.queensu.ca/
  - status: 0
    url: https://data.queensu.ca/
  reason: tenant-only
  state: none
created: '2026-06-03'
description: 'Queen''s University at Kingston is a public research university in Kingston, Ontario, Canada — a member of the U15 group of Canadian research universities, serving more than 25,000 students. Its machine-readable footprint is small, and stating it honestly matters more than inflating it: Queen''s operates no public developer portal, no institution-run open-data API, and no published course, timetable, or registrar contract. api.queensu.ca, developer.queensu.ca and data.queensu.ca do not resolve. What Queen''s genuinely operates and publishes on its own domain is federated identity — a Shibboleth Identity Provider serving SAML 2.0 metadata at login.queensu.ca — and an authored llms.txt directing AI agents to official sources. Its two research-data surfaces are real institutional facts but are tenant deployments, not Queen''s engineering: QSpace, the institutional repository, now runs as DSpace 8.4 on Scholaris, the shared service of the Ontario Council of University Libraries,
  and the Queen''s University Dataverse Collection lives inside Borealis, the national Dataverse operated by Scholars Portal. Both expose live REST and OAI-PMH interfaces, and both contracts belong to their platforms. An earlier profile of this repository carried 36 OpenAPI definitions titled after Queen''s; every one of them was the Dataverse product''s own contract, and they have been removed.'
finops:
- has_sources: true
  method: generated
  name: Queen's University at Kingston Finops
  primary_unit: ''
  service_category: Education
  slug: queens-university-at-kingston-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/queens-university-at-kingston.png
layout: provider
modified: '2026-08-30'
name: Queen's University at Kingston
nav: Providers
network: true
overview: 'Queen''s University at Kingston is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Canada, and Ontario.


  Queen''s University at Kingston''s developer surface includes support, GitHub presence, engineering blog, authentication, and 19 more developer resources.'
plans:
- name: Queen's University at Kingston Plans Pricing
  plan_count: 2
  slug: queens-university-at-kingston-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Queen's University at Kingston Rate Limits
  slug: queens-university-at-kingston-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/queens-university-at-kingston/queens-university-at-kingston-2026-06-20T192420.png
security:
- kind: authentication
  name: Queen's University at Kingston Authentication
  slug: queens-university-at-kingston-authentication
  summary_line: saml2 · 3 schemes
- kind: domain-security
  name: Queen's University at Kingston Domain Security
  slug: queens-university-at-kingston-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: queens-university-at-kingston
tags:
- University
- Higher Education
- Education
- Canada
- Ontario
- U15
- Public Research University
- Research Data
- Institutional Repository
- Identity Federation
- OAI-PMH
- Library
website: https://www.queensu.ca/
---
