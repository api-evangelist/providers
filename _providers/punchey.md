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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/punchey/hosts/punchey-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/punchey-hosts.yml
- group: other
  href: https://artifacts.apis.io/punchey/vendors/punchey-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/punchey-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.punchey.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.punchey.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://app.punchey.com/press
- group: start
  title: ''
  type: Login
  url: https://live.punchey.com/profile/login
- group: auth
  href: https://artifacts.apis.io/punchey/security/punchey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/punchey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.punchey.com
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.punchey.com despite probing known spec paths.
  evidence:
  - status: 404
    url: https://api.punchey.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Punchey provides payments and software solutions tailored for local service businesses. Their platform helps small business owners manage operations, grow revenue, and access powerful technology typically reserved for larger enterprises. Punchey emphasizes community support, offering industry‑specific apps and tools to streamline financial transactions, customer management, and business analytics.
image: https://www.punchey.com/images/hero-image.png
layout: provider
modified: '2026-12-20'
name: Punchey
nav: Providers
network: true
overview: 'Punchey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Software, Small Business, Local Services, and Fintech.


  Punchey''s developer surface includes support and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 9.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Punchey Domain Security
  slug: punchey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: punchey
tags:
- Payments
- Software
- Small Business
- Local Services
- Fintech
website: https://www.punchey.com
---
