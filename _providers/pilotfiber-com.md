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
- group: agent
  href: https://artifacts.apis.io/pilotfiber-com/llms/pilotfiber-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pilotfiber-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pilotfiber-com/hosts/pilotfiber-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pilotfiber-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pilotfiber-com/vendors/pilotfiber-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pilotfiber-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.pilotfiber.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.pilotfiber.com/news/boldyn-acquisition.html
- group: start
  title: ''
  type: Login
  url: https://dashboard.pilotfiber.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PilotFiber
- group: auth
  href: https://artifacts.apis.io/pilotfiber-com/security/pilotfiber-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pilotfiber-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pilotfiber.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.pilotfiber.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Pilot provides fiber internet services for businesses and residential customers across the United States, offering dedicated internet, dark fiber, IP transit, wavelength, and Ethernet solutions. The company focuses on high-performance network connectivity, leveraging its own fiber infrastructure to deliver reliable, low-latency connections for enterprises, data centers, and cloud services. Pilot aims to simplify network provisioning with transparent pricing and scalable solutions, supporting a range of bandwidth needs from small offices to large-scale deployments.
image: https://pilotfiber.com/images/og-image.jpg
layout: provider
modified: '2026-10-25'
name: Pilot
nav: Providers
network: true
overview: 'Pilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fiber, Internet, Networking, Enterprise, and Connectivity.


  Pilot''s developer surface includes support and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pilotfiber-com/pilotfiber-com-2026-11-03T141220.png
security:
- kind: domain-security
  name: Pilot Domain Security
  slug: pilotfiber-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pilotfiber-com
tags:
- Fiber
- Internet
- Networking
- Enterprise
- Connectivity
website: https://www.pilotfiber.com
---
