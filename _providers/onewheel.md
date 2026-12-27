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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/onewheel/llms/onewheel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onewheel-llms.txt
- group: agent
  href: https://artifacts.apis.io/onewheel/well-known/onewheel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onewheel-well-known.yml
- group: other
  href: https://artifacts.apis.io/onewheel/hosts/onewheel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onewheel-hosts.yml
- group: other
  href: https://artifacts.apis.io/onewheel/vendors/onewheel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onewheel-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onewheel.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://onewheel.com/pages/press
- group: company
  title: ''
  type: Blog
  url: https://onewheel.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/onewheel/security/onewheel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onewheel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onewheel/security/onewheel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onewheel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onewheel.com
- group: operate
  title: ''
  type: Support
  url: https://onewheel.com/pages/support
- group: docs
  title: ''
  type: Documentation
  url: https://onewheel.com/pages/about-us
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or developer program is available; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://onewheel.com/api
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Onewheel, also known as Future Motion, designs and manufactures self‑balancing electric skateboards that allow riders to cruise on a single wheel. Founded in 2013, the company focuses on innovative personal mobility, offering products like the Onewheel GT, Pint, and XR series. Their platform combines hardware, software, and a mobile app to provide ride data, firmware updates, and community features. Onewheel aims to redefine urban transportation with a blend of technology and fun, targeting both enthusiasts and everyday commuters.
image: https://cdn.shopify.com/s/files/1/0696/2011/files/onewheel-logo.png?height=628&pad_color=fff&v=1657832657&width=1200
layout: provider
modified: '2026-12-17'
name: Onewheel
nav: Providers
network: true
overview: 'Onewheel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Skateboard, Mobility, Consumer Electronics, and Hardware.


  Onewheel''s developer surface includes engineering blog, support, documentation, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onewheel Domain Security
  slug: onewheel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Onewheel Vulnerability Disclosure
  slug: onewheel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onewheel
tags:
- Company
- Electric Skateboard
- Mobility
- Consumer Electronics
- Hardware
- Software
website: https://onewheel.com
---
