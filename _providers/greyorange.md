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
api_count: 1
apis:
- description: API documentation for GreyOrange's robotics and supply chain automation platform.
  name: GreyOrange API
  slug: greyorange-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/greyorange/hosts/greyorange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greyorange-hosts.yml
- group: other
  href: https://artifacts.apis.io/greyorange/vendors/greyorange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greyorange-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greyorange.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.greyorange.com/insights/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.greyorange.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.greyorange.com/home/en-us/
- group: auth
  href: https://artifacts.apis.io/greyorange/security/greyorange-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greyorange-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greyorange/security/greyorange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greyorange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.greyorange.com/
coverage:
  checked: '2026-12-02'
  detail: OpenAPI spec URL redirects to Google OAuth login, indicating authentication required.
  evidence:
  - status: 200
    url: https://docs.greyorange.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-02'
description: GreyOrange is a global robotics and supply chain automation company that designs, manufactures, and deploys AI‑driven robotic solutions for warehouses and fulfillment centers. Their portfolio includes autonomous mobile robots, robotic picking systems, and software platforms that orchestrate material handling, inventory management, and order fulfillment. GreyOrange serves customers across retail, e‑commerce, 3PL, and manufacturing sectors, helping them increase efficiency, reduce labor costs, and scale operations. The company emphasizes innovation in AI, computer vision, and cloud‑based orchestration to enable flexible, high‑throughput fulfillment solutions worldwide.
image: https://www.greyorange.com/wp-content/uploads/2026/02/The-AI-You-Can-See.png
layout: provider
modified: '2026-12-02'
name: GreyOrange
nav: Providers
network: true
overview: 'GreyOrange is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Supply Chain, Automation, Warehouse, and Artificial Intelligence.


  GreyOrange''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.1
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/greyorange/greyorange-2026-12-08T213310.png
security:
- kind: domain-security
  name: GreyOrange Domain Security
  slug: greyorange-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GreyOrange Vulnerability Disclosure
  slug: greyorange-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: greyorange
tags:
- Robotics
- Supply Chain
- Automation
- Warehouse
- Artificial Intelligence
website: https://www.greyorange.com/
---
