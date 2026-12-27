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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/hai-robotics/hosts/hai-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hai-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/hai-robotics/vendors/hai-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hai-robotics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hairobotics.com/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.hairobotics.com/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hairobotics.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hairobotics.com/news
- group: company
  title: ''
  type: Blog
  url: https://blog.hairobotics.com/
- group: auth
  href: https://artifacts.apis.io/hai-robotics/security/hai-robotics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hai-robotics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hai-robotics/security/hai-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hai-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hairobotics.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.hairobotics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hai Robotics provides advanced warehouse robotics and automation solutions, developing modular robotic picking systems, climbing robots, and AI-driven software platforms to optimize fulfillment centers and distribution warehouses. Their portfolio includes the HaiPick series, HaiClimber, HaiSafety, and the HaiQ software suite, serving e‑commerce, retail, grocery, and logistics industries worldwide.
image: https://www.hairobotics.com/sites/default/files/2025-03/haipick-climb-banner_1920x800.jpg
layout: provider
modified: '2026-12-03'
name: Hai Robotics
nav: Providers
network: true
overview: 'Hai Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse, Automation, and Artificial Intelligence.


  Hai Robotics'' developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hai-robotics/hai-robotics-2026-12-08T213730.png
security:
- kind: domain-security
  name: Hai Robotics Domain Security
  slug: hai-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hai Robotics Vulnerability Disclosure
  slug: hai-robotics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hai-robotics
tags:
- Company
- Robotics
- Warehouse
- Automation
- Artificial Intelligence
website: https://www.hairobotics.com/
---
