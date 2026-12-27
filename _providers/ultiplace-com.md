---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Ultiplace virtual event platform
  name: Ultiplace Public API
  slug: ultiplace-public-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ultiplace-com/plans/ultiplace-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ultiplace-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ultiplace-com/conformance/ultiplace-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ultiplace-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ultiplace-com/llms/ultiplace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ultiplace-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ultiplace-com/hosts/ultiplace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ultiplace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ultiplace-com/vendors/ultiplace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ultiplace-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ultiplace.com/legal/mentions-legales
- group: start
  title: ''
  type: Login
  url: https://www.ultiplace.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ultiplace.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.ultiplace.com/ai/api-reference
- group: auth
  href: https://artifacts.apis.io/ultiplace-com/authentication/ultiplace-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ultiplace-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ultiplace-com/security/ultiplace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ultiplace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ultiplace.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://ultiplace.com/openapi.json
  - status: null
    url: https://www.ultiplace.com/openapi.json
  - status: 401
    url: https://www.ultiplace.com/api/mcp
  - status: 200
    url: https://ultiplace.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Ultiplace is a French platform that provides a comprehensive directory of professional trade shows and virtual exhibitions created with AI. It offers users the ability to generate, explore, and attend both physical and immersive 2D/3D virtual salons across various sectors such as technology, health, education, and industry. The service includes AI‑driven salon creation, searchable event listings, and tools for organizers to manage stands and networking, all accessible via a free visitor account.
image: https://www.ultiplace.com/homepage/OG.jpg
layout: provider
modified: '2026-11-27'
name: Ultiplace
nav: Providers
network: true
overview: 'Ultiplace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Trade Shows, Artificial Intelligence, Virtual Events, Directory, and France.


  Ultiplace''s developer surface includes documentation, API reference, authentication, and 9 more developer resources.'
plans:
- name: Ultiplace Plans Pricing
  plan_count: 3
  slug: ultiplace-com-plans-pricing
random_paper: 7
scopes:
- name: Ultiplace Scopes
  scope_count: 0
  slug: ultiplace-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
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
  previous_composite: 23.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ultiplace Authentication
  slug: ultiplace-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ultiplace Domain Security
  slug: ultiplace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ultiplace-com
tags:
- Trade Shows
- Artificial Intelligence
- Virtual Events
- Directory
- France
website: https://ultiplace.com/
---
