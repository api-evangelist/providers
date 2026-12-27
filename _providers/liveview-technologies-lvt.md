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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liveview-technologies-lvt/plans/liveview-technologies-lvt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveview-technologies-lvt-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/liveview-technologies-lvt/llms/liveview-technologies-lvt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveview-technologies-lvt-llms.txt
- group: other
  href: https://artifacts.apis.io/liveview-technologies-lvt/hosts/liveview-technologies-lvt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liveview-technologies-lvt-hosts.yml
- group: other
  href: https://artifacts.apis.io/liveview-technologies-lvt/vendors/liveview-technologies-lvt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liveview-technologies-lvt-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lvt.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lvt.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lvt.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.lvt.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.lvt.com/blog
- group: auth
  href: https://artifacts.apis.io/liveview-technologies-lvt/security/liveview-technologies-lvt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liveview-technologies-lvt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liveview-technologies-lvt/security/liveview-technologies-lvt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveview-technologies-lvt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lvt.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.lvt.com/
  - status: 200
    url: https://www.hiive.com/securities/liveview-technologies-lvt-stock
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: LiveView Technologies (LVT) supplies AI‑driven mobile security units that provide full‑site coverage and real‑time data analytics for brands in retail, commercial, industrial, and public‑sector environments. The solution deploys instantly to deter theft, loitering, vandalism, illegal dumping and other threats, while offering 24/7 visibility, perimeter defense and incident reduction.
image: https://cdn.prod.website-files.com/674d649ddd92d4cd09236107/6848c7616683823ae0acc47c_a61093f6d3186e071147c4359eed84e2_lvt-open-graph-preview_v1.jpg
layout: provider
modified: '2026-12-06'
name: Liveview Technologies Lvt
nav: Providers
network: true
overview: 'Liveview Technologies Lvt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Surveillance, Artificial Intelligence, Mobile Security, and Retail Security.


  Liveview Technologies Lvt''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Liveview Technologies Lvt Plans Pricing
  plan_count: 3
  slug: liveview-technologies-lvt-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liveview-technologies-lvt/liveview-technologies-lvt-2026-12-08T225018.png
security:
- kind: domain-security
  name: Liveview Technologies Lvt Domain Security
  slug: liveview-technologies-lvt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Liveview Technologies Lvt Vulnerability Disclosure
  slug: liveview-technologies-lvt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: liveview-technologies-lvt
tags:
- Security
- Surveillance
- Artificial Intelligence
- Mobile Security
- Retail Security
- Public Safety
website: https://www.lvt.com/
---
