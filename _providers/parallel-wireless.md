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
  href: https://artifacts.apis.io/parallel-wireless/hosts/parallel-wireless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallel-wireless-hosts.yml
- group: other
  href: https://artifacts.apis.io/parallel-wireless/vendors/parallel-wireless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallel-wireless-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.parallelwireless.com/company/contact-us/support/
- group: company
  title: ''
  type: Newsroom
  url: https://www.parallelwireless.com/company/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.parallelwireless.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parallelwireless.com/blog/state-of-open-ran/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallelwireless
- group: auth
  href: https://artifacts.apis.io/parallel-wireless/security/parallel-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-wireless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parallelwireless.com/
coverage:
  checked: '2026-12-18'
  detail: Developer portal renders pages via JavaScript and provides no machine‑readable OpenAPI spec despite public documentation.
  evidence:
  - status: 200
    url: https://portal.parallelwireless.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Parallel Wireless provides open RAN solutions that enable mobile network operators to deploy, manage, and evolve their wireless infrastructure with software‑defined, virtualized technology. The company offers a portfolio of hardware, software, and services covering 2G/3G/4G/5G, private LTE, and cloud‑native architectures, helping carriers accelerate network rollout, improve performance, and reduce costs. Founded by industry veterans, Parallel Wireless aims to drive innovation and interoperability across the telecom ecosystem.
image: https://www.parallelwireless.com/wp-content/uploads/Parallel-SS.jpg
layout: provider
modified: '2026-12-18'
name: Parallel Wireless
nav: Providers
network: true
overview: 'Parallel Wireless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Open RAN, 5G, Software Defined Networking, and Cloud-Native.


  Parallel Wireless'' developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parallel Wireless Domain Security
  slug: parallel-wireless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parallel-wireless
tags:
- Telecommunications
- Open RAN
- 5G
- Software Defined Networking
- Cloud-Native
website: https://www.parallelwireless.com/
---
