---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for SWATGenX model bundle structure, input files, PFAS transport, engine I/O, MODFLOW coupling, calibration artifacts, and Python package.
  name: SWATGenX API
  slug: swatgenx-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/swatgenx-com/security/swatgenx-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/swatgenx-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/swatgenx-com/llms/swatgenx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swatgenx-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/swatgenx-com/well-known/swatgenx-com-swatgenx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swatgenx-com-swatgenx-security.txt
- group: auth
  href: https://artifacts.apis.io/swatgenx-com/well-known/swatgenx-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swatgenx-com-security.txt
- group: agent
  href: https://artifacts.apis.io/swatgenx-com/well-known/swatgenx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swatgenx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/swatgenx-com/hosts/swatgenx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swatgenx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/swatgenx-com/vendors/swatgenx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swatgenx-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/swatgenx-com/packages/swatgenx-com-packages.yml
  title: ''
  type: SDKs
  url: packages/swatgenx-com-packages.yml
- group: build
  href: https://artifacts.apis.io/swatgenx-com/packages/swatgenx-com-packages.yml
  title: ''
  type: Packages
  url: packages/swatgenx-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swatgenx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swatgenx.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.swatgenx.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rafiei-vahid
- group: docs
  title: ''
  type: Documentation
  url: https://www.swatgenx.com/docs
- group: auth
  href: https://artifacts.apis.io/swatgenx-com/security/swatgenx-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swatgenx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swatgenx-com/security/swatgenx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swatgenx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swatgenx.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://www.swatgenx.com/mcp
  - status: 401
    url: https://swatgenx.com/mcp
  - status: 401
    url: https://media.swatgenx.com/graphql
  - status: 401
    url: https://media.swatgenx.com/mcp
  - status: 200
    url: https://swatgenx.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: SWATGenX builds high-resolution SWAT+ watershed models from national data across the conterminous United States; a groundwater study (offered in Michigan Lower Peninsula, Indiana, Minnesota, Ohio, Wisconsin) also builds a steady-state MODFLOW 6 groundwater model; daily two-way SWAT+/MODFLOW 6 coupling is in the engine, not yet in an automatic build. It was founded and is developed by Vahid Rafiei, and is operated by SWATGENX LLC, a Michigan limited liability company. It is not affiliated with any university or government agency.
image: https://www.swatgenx.com/static/images/og/home.png?v=20261006
layout: provider
modified: '2026-11-25'
name: SWATGenX
nav: Providers
network: true
overview: 'SWATGenX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Watershed, Modeling, SWAT+, and Groundwater.


  SWATGenX''s developer surface includes documentation and 16 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SWATGenX Domain Security
  slug: swatgenx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SWATGenX Vulnerability Disclosure
  slug: swatgenx-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swatgenx-com
tags:
- Company
- Watershed
- Modeling
- SWAT+
- Groundwater
website: https://swatgenx.com/
---
