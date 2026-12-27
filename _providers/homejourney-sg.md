---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Homejourney platform providing property listings, mortgage guidance, home services and market analysis.
  name: Homejourney API
  slug: homejourney-api
- baseURL: https://platform-api.homejourney.sg/v1
  baseurl_source: declared
  description: 'Homejourney API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Homejourney API
  slug: homejourney-sg-api
artifact_total: 13
asyncapis:
- description: ''
  name: Homejourney Sg Webhooks
  slug: homejourney-sg-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/homejourney-sg/plans/homejourney-sg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homejourney-sg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/rules/homejourney-sg-rules.yml
  title: ''
  type: Spectral
  url: rules/homejourney-sg-rules.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/json-ld/homejourney-sg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homejourney-sg-context.jsonld
- group: design
  href: https://artifacts.apis.io/homejourney-sg/vocabulary/homejourney-sg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homejourney-sg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/asyncapi/homejourney-sg-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/homejourney-sg-webhooks.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/data-model/homejourney-sg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homejourney-sg-data-model.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/conventions/homejourney-sg-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/homejourney-sg-conventions.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/conventions/homejourney-sg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/homejourney-sg-conventions.yml
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/authentication/homejourney-sg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/homejourney-sg-authentication.yml
- group: design
  href: https://artifacts.apis.io/homejourney-sg/conformance/homejourney-sg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homejourney-sg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homejourney-sg/llms/homejourney-sg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homejourney-sg-llms.txt
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/well-known/homejourney-sg-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homejourney-sg-status-security.txt
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/well-known/homejourney-sg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homejourney-sg-security.txt
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/well-known/homejourney-sg-homejourney-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homejourney-sg-homejourney-security.txt
- group: agent
  href: https://artifacts.apis.io/homejourney-sg/well-known/homejourney-sg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homejourney-sg-well-known.yml
- group: other
  href: https://artifacts.apis.io/homejourney-sg/hosts/homejourney-sg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homejourney-sg-hosts.yml
- group: other
  href: https://artifacts.apis.io/homejourney-sg/vendors/homejourney-sg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homejourney-sg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homejourney.sg/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.homejourney.sg/
- group: auth
  title: ''
  type: Security
  url: https://www.homejourney.sg/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.homejourney.sg/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homejourney.sg/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.homejourney.sg/pricing
- group: start
  title: ''
  type: Login
  url: https://www.homejourney.sg/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.homejourney.sg/api/platform/v1/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.homejourney.sg/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.homejourney.sg/blog
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/security/homejourney-sg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/homejourney-sg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/homejourney-sg/security/homejourney-sg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homejourney-sg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homejourney.sg/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.homejourney.sg/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.homejourney.sg/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.homejourney.sg/
created: '2026-11-11'
description: Homejourney is a Singapore‑based platform that combines property listings, mortgage guidance, home services, and market analysis in one place. Users can buy, rent, or sell properties, access trusted home‑service providers, compare home‑loan options, and explore market research. The service also offers AI‑driven assistance for property searches and integrates solutions for businesses and service providers.
image: https://www.homejourney.sg/opengraph-image?d2138065fdf06893
json_schemas:
- name: GetDevelopersCurrentProjectsResponse
  property_count: 1
  slug: homejourney-sg-get-developers-current-projects-response
- name: GetOrganizationsCurrentResponse
  property_count: 7
  slug: homejourney-sg-get-organizations-current-response
- name: GetSitesResponse
  property_count: 1
  slug: homejourney-sg-get-sites-response
- name: GetWorkspacesCurrentResponse
  property_count: 7
  slug: homejourney-sg-get-workspaces-current-response
jsonld:
- class_count: 4
  name: Homejourney Sg Context
  property_count: 0
  slug: homejourney-sg-context
layout: provider
modified: '2026-11-11'
name: Homejourney
nav: Providers
network: true
overview: 'Homejourney is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Mortgage, Home Services, Singapore, and Platform.


  The Homejourney catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Homejourney''s developer surface includes authentication, sandbox, pricing, documentation, changelog, engineering blog, API reference, and 26 more developer resources.'
plans:
- name: Homejourney Plans Pricing
  plan_count: 1
  slug: homejourney-sg-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Homejourney API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: homejourney-sg-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 45.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Homejourney Authentication
  slug: homejourney-sg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Homejourney Domain Security
  slug: homejourney-sg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Homejourney Vulnerability Disclosure
  slug: homejourney-sg-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: homejourney-sg
tags:
- Real Estate
- Mortgage
- Home Services
- Singapore
- Platform
website: https://homejourney.sg/
---
