---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.groundflag.com/api/v1/public
  baseurl_source: declared
  description: 'Groundflag API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Groundflag API
  slug: groundflag-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/groundflag-com/plans/groundflag-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundflag-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groundflag-com/rules/groundflag-com-rules.yml
  title: ''
  type: Spectral
  url: rules/groundflag-com-rules.yml
- group: design
  href: https://artifacts.apis.io/groundflag-com/vocabulary/groundflag-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groundflag-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/groundflag-com/conformance/groundflag-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundflag-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundflag-com/llms/groundflag-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundflag-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/groundflag-com/well-known/groundflag-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundflag-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundflag-com/hosts/groundflag-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundflag-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/groundflag-com/vendors/groundflag-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groundflag-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://groundflag.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.groundflag.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://groundflag.com/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.groundflag.com/
- group: docs
  title: ''
  type: APIReference
  url: https://groundflag.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/groundflag-com/security/groundflag-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundflag-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundflag.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://groundflag.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groundflag.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groundflag.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.groundflag.com/mcp
  - status: 401
    url: https://blog.groundflag.com/mcp
  - status: 401
    url: https://dashboard.groundflag.com/mcp
  - status: 200
    url: https://groundflag.com/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Groundflag provides construction management software for US contractors, offering tools for estimates, scheduling, crew time tracking, daily logs, change orders, and invoicing. Available in English, Spanish, and Portuguese, the platform helps contractors streamline project workflows and improve communication across teams.
image: https://groundflag.com/logo-1200.png
layout: provider
modified: '2026-11-10'
name: Groundflag
nav: Providers
network: true
overview: 'Groundflag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Management, Software, Contractors, and US.


  The Groundflag catalog on APIs.io includes 1 Spectral governance ruleset.


  Groundflag''s developer surface includes support, engineering blog, getting-started guide, documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: Groundflag Plans Pricing
  plan_count: 3
  slug: groundflag-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Groundflag API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: groundflag-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groundflag-com/groundflag-com-2026-12-08T213401.png
security:
- kind: domain-security
  name: Groundflag Domain Security
  slug: groundflag-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groundflag-com
tags:
- Construction
- Management
- Software
- Contractors
- US
website: https://groundflag.com/
---
