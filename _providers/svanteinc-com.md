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
- description: Svante provides digital services for carbon capture technology, but no public machine‑readable API contract was found.
  name: Svante API
  slug: svante-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/svanteinc-com/well-known/svanteinc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svanteinc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/svanteinc-com/hosts/svanteinc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svanteinc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/svanteinc-com/vendors/svanteinc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svanteinc-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://svanteinc.com/news/
- group: auth
  href: https://artifacts.apis.io/svanteinc-com/security/svanteinc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svanteinc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svanteinc.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.svanteinc.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.svanteinc.com/development-company/
- group: docs
  title: ''
  type: APIReference
  url: https://www.svanteinc.com/technology/
- group: operate
  title: ''
  type: Support
  url: https://www.svanteinc.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.svanteinc.com/news-insights/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite probing API host and docs.
  evidence:
  - status: 0
    url: https://api.svanteinc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Svanteinc is a forward‑thinking carbon capture technology company that develops innovative solid sorbent filters and scalable carbon removal solutions. The firm offers digital services, OEM design, and development capabilities to accelerate a sustainable future. It engages investors, partners, and customers through its technology platforms and aims to address climate change by providing efficient, low‑cost carbon capture and utilization.
image: https://www.svanteinc.com/wp-content/uploads/2022/12/social-card-svante-home-1.png
layout: provider
modified: '2026-12-14'
name: Svante
nav: Providers
network: true
overview: 'Svante is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Capture, Industrial Emissions, Solid Sorbents, Modular Technology, and Environmental Solutions.


  Svante''s developer surface includes documentation, API reference, support, engineering blog, and 7 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Svante Domain Security
  slug: svanteinc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: svanteinc-com
tags:
- Carbon Capture
- Industrial Emissions
- Solid Sorbents
- Modular Technology
- Environmental Solutions
website: https://svanteinc.com
---
