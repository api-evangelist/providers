---
access_model:
  confidence: high
  label: Free · No signup required
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - conformance
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EPFL Agentic Access
  operation_count: 30
  slug: epfl-agentic-access
  summary_line: 30 operations
api_count: 3
apis:
- baseURL: https://actu.epfl.ch/api/v1/
  baseurl_source: declared
  description: 'EPFL''s public news API, serving the Actu newsroom — news, projects, channels, faculties, categories, themes and publics. Django REST Framework, read-only (Allow: GET, HEAD, OPTIONS), unauthenticated b'
  name: EPFL Actu News API
  slug: actu-news-api
- baseURL: https://memento.epfl.ch/api/v1/
  baseurl_source: declared
  description: EPFL's public events and agenda API, serving the Memento calendar — events, mementos, registrations, domains, categories, faculties, spoken languages and vulgarizations. Django REST Framework, read-on
  name: EPFL Memento Events API
  slug: memento-events-api
- description: Infoscience is EPFL's institutional repository and CRIS, self-hosted on EPFL infrastructure and running DSpace-CRIS. It exposes a HAL/HATEOAS REST API rooted at /server/api with 40+ link relations, an
  name: EPFL Infoscience Institutional Repository
  slug: infoscience
- description: EPFL Graph Search is an EPFL-built knowledge-graph search over EPFL concepts, people, units and publications. It has a live HTTP API router — every /api/* path returns a JSON {"message":"Route not fou
  name: EPFL Graph Search
  slug: graphsearch
- description: EPFL's institutional URL shortener publishes an API page describing token-authenticated link creation. Access is gated to EPFL community members holding an institutional token, so it is a real institu
  name: EPFL go.epfl.ch URL Shortener API
  slug: go-url-shortener
- description: EPFL is a registered member of SWITCHaai, the Swiss academic identity federation, which is exported to eduGAIN. Seventeen entityIDs containing "epfl" appear in the federation aggregate. EPFL's identit
  name: EPFL SAML Identity Federation Entities
  slug: identity-federation
- description: EPFL's SAML identity provider is delivered by SWITCH edu-ID as a hosted, EPFL-branded IdP. The relationship is a real institutional fact — EPFL authenticates its community through it and its entity is
  name: EPFL Identity Provider (SWITCH edu-ID, tenant)
  slug: eduid-idp
- description: EPFL's library discovery and resolution run on Ex Libris Primo VE with Alma behind it, delivered through SLSP (Swiss Library Service Platform). EPFL's holdings, EPFL's patrons, EPFL's branded entry po
  name: EPFL Library Discovery on swisscovery (Ex Libris, tenant)
  slug: swisscovery-library
- baseURL: https://getprime.epfl.ch
  baseurl_source: contract
  description: The Primers API from EPFL — 1 operation(s) for primers.
  name: EPFL Primers API
  slug: epfl-primers-api
artifact_total: 38
collections:
- collection_type: open
  name: EPFL Categories API
  slug: open-epfl-categories-api
- collection_type: open
  name: EPFL Channels API
  slug: open-epfl-channels-api
- collection_type: open
  name: EPFL Domains API
  slug: open-epfl-domains-api
- collection_type: open
  name: EPFL Events API
  slug: open-epfl-events-api
- collection_type: open
  name: EPFL Faculties API
  slug: open-epfl-faculties-api
- collection_type: open
  name: EPFL Mementos API
  slug: open-epfl-mementos-api
- collection_type: open
  name: EPFL News API
  slug: open-epfl-news-api
- collection_type: open
  name: EPFL Projects API
  slug: open-epfl-projects-api
- collection_type: open
  name: EPFL Publics API
  slug: open-epfl-publics-api
- collection_type: open
  name: EPFL Registrations API
  slug: open-epfl-registrations-api
- collection_type: open
  name: EPFL Spoken Languages API
  slug: open-epfl-spoken-languages-api
- collection_type: open
  name: EPFL Themes API
  slug: open-epfl-themes-api
- collection_type: open
  name: EPFL Vulgarizations API
  slug: open-epfl-vulgarizations-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.epfl.ch
- group: learn
  title: ''
  type: CourseCatalog
  url: https://edu.epfl.ch/
- group: other
  title: ''
  type: ResearchRepository
  url: https://infoscience.epfl.ch/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://epfl.swisscovery.ch/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.aai.switch.ch/metadata.switchaai.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.epfl.ch/research/facilities/scitas/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.epfl.ch/education/teaching/index-html/ai-teaching/guidelines-for-the-use-of-ai-in-teaching-at-epfl/
- group: build
  title: ''
  type: AITooling
  url: https://www.epfl.ch/education/teaching/index-html/ai-teaching/
- group: docs
  title: ''
  type: Documentation
  url: https://actu.epfl.ch/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://memento.epfl.ch/api/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epfl.ch/about/overview/regulations-and-guidelines/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epfl.ch/about/presidency/presidents-team/legal-affairs/epfl-privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.epfl.ch/campus/library/
- group: company
  title: ''
  type: Blog
  url: https://actu.epfl.ch/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epfl-si
- group: build
  title: ''
  type: GitHub
  url: https://github.com/epfl-si
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/epfl/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.epfl.ch/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/epfl/conformance/epfl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epfl-conformance.yml
- group: auth
  href: https://artifacts.apis.io/epfl/scopes/epfl-scopes.yml
  title: ''
  type: Scopes
  url: scopes/epfl-scopes.yml
- group: design
  href: https://artifacts.apis.io/epfl/errors/epfl-problem-types.yml
  title: ''
  type: Errors
  url: errors/epfl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epfl/lifecycle/epfl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epfl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epfl/vocabulary/epfl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epfl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/epfl/json-ld/epfl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epfl-context.jsonld
- group: design
  href: https://artifacts.apis.io/epfl/rules/epfl-rules.yml
  title: ''
  type: Rules
  url: rules/epfl-rules.yml
- group: agent
  href: https://artifacts.apis.io/epfl/agentic-access/epfl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epfl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/epfl/security/epfl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epfl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epfl/security/epfl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epfl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/epfl/authentication/epfl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epfl-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/epfl/plans/epfl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epfl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epfl/rate-limits/epfl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epfl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epfl/finops/epfl-finops.yml
  title: ''
  type: FinOps
  url: finops/epfl-finops.yml
- group: other
  href: https://artifacts.apis.io/epfl/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/epfl/privacy/epfl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epfl-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/epfl/ai-preferences/epfl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epfl-ai-preferences.yml
created: '2026-06-03'
description: 'EPFL (École polytechnique fédérale de Lausanne) is a Swiss federal institute of technology in Lausanne and one of the two federal technical universities in the ETH Domain. Measured on what it actually operates rather than what runs under its name, EPFL is unusual among research universities: it runs FOUR public, unauthenticated APIs on its own registrable domain. The Actu news API (actu.epfl.ch) and the Memento events API (memento.epfl.ch) are Django REST Framework services with live interactive CoreAPI documentation; Infoscience (infoscience.epfl.ch) is EPFL''s self-hosted DSpace-CRIS repository serving a HAL/HATEOAS REST API and a working OAI-PMH provider; and GETprime (getprime.epfl.ch), from the Gene Expression Core Facility, answers primer-design queries over HTTP. EPFL publishes no OpenAPI for any of them and operates no developer portal, no API gateway (api.epfl.ch resolves only to RFC 1918 space), no plans, no rate-limit documentation and no deprecation policy — every
  OpenAPI in this repo is derived by API Evangelist and marked as such. Its library discovery runs on Ex Libris Primo/Alma through the SLSP consortium and its identity provider endpoint is hosted by SWITCH edu-ID; both are recorded here as tenant relationships, not as EPFL engineering. There is no public course-catalog or timetable API.'
examples:
- key_count: 4
  name: EPFL Listevents Example
  slug: epfl-listEvents-example
- key_count: 4
  name: EPFL Listnews Example
  slug: epfl-listNews-example
finops:
- has_sources: true
  method: generated
  name: EPFL Finops
  primary_unit: ''
  service_category: Education
  slug: epfl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epfl.png
json_schemas:
- name: EPFL Memento Event
  property_count: 38
  slug: epfl-event
- name: EPFL Actu News
  property_count: 26
  slug: epfl-news
json_structures:
- name: EPFL Event Structure
  property_count: 25
  slug: epfl-event-structure
- name: EPFL News Structure
  property_count: 21
  slug: epfl-news-structure
jsonld:
- class_count: 27
  name: Epfl Context
  property_count: 12
  slug: epfl-context
layout: provider
modified: '2026-08-19'
name: EPFL
nav: Providers
network: true
overview: 'EPFL publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Actu News API, Memento Events API, Primers API, and 6 more. Tagged areas include University, Higher Education, Education, Technical University, and Research.


  The EPFL catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  EPFL''s developer surface includes documentation, API reference, support, engineering blog, GitHub presence, authentication, and 29 more developer resources.'
plans:
- name: EPFL Plans Pricing
  plan_count: 2
  slug: epfl-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: EPFL Rate Limits
  slug: epfl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EPFL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: epfl-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: EPFL API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: epfl-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 18.4
      score: 39.4
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.81
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.0
    catalog_earned_first_party: 8.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 26.7
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 14
      marker_coverage: 100.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/epfl/epfl-2026-06-20T180750.png
security:
- kind: authentication
  name: EPFL Authentication
  slug: epfl-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: EPFL Domain Security
  slug: epfl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EPFL Vulnerability Disclosure
  slug: epfl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: epfl
tags:
- University
- Higher Education
- Education
- Technical University
- Research
- Research Repository
- Open Access
- Identity Federation
- News
- Event
- Switzerland
- Europe
website: https://www.epfl.ch
---
