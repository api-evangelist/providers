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
api_count: 1
apis:
- description: API for Virtual Instruments platform providing virtual sensor data and analytics.
  name: Virtual Instruments API
  slug: virtual-instruments-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/virtualinstruments-com/well-known/virtualinstruments-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/virtualinstruments-com-status-security.txt
- group: agent
  href: https://artifacts.apis.io/virtualinstruments-com/well-known/virtualinstruments-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/virtualinstruments-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/virtualinstruments-com/vendors/virtualinstruments-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/virtualinstruments-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/virtualinstruments-com/hosts/virtualinstruments-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virtualinstruments-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.virtana.com/trust/
- group: operate
  title: ''
  type: Support
  url: https://www.virtana.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.virtana.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtana.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.virtana.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.virtana.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.virtana.com/blog/
- group: company
  title: ''
  type: Website
  url: https://virtualinstruments.com
- group: auth
  href: https://artifacts.apis.io/virtualinstruments-com/security/virtualinstruments-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtualinstruments-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/virtualinstruments-com/privacy/virtualinstruments-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtualinstruments-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virtualinstruments-com/compliance/virtualinstruments-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/virtualinstruments-com-compliance.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s documented docs host.
  evidence:
  - status: 200
    url: https://docs.virtana.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Virtual Instruments provides a platform for virtual instrumentation and data acquisition, enabling developers to integrate hardware-like measurement capabilities into software applications via APIs. The company focuses on delivering scalable, cloud‑native solutions for test and measurement, supporting a range of industries including manufacturing, research, and IoT. Their services include virtual sensor data streams, real‑time analytics, and SDKs for multiple programming languages, aiming to simplify complex instrumentation workflows for modern developers.
image: https://www.virtana.com/wp-content/uploads/2x_Virtana-Wordmark-Two-Stripes-Three-Color-Dark-Blue.jpg
layout: provider
modified: '2026-10-29'
name: Virtual Instruments
nav: Providers
network: true
overview: 'Virtual Instruments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Instruments, Data Acquisition, Instrumentation, and Cloud Services.


  Virtual Instruments'' developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtualinstruments-com/virtualinstruments-com-2026-11-03T145839.png
security:
- kind: domain-security
  name: Virtual Instruments Domain Security
  slug: virtualinstruments-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: virtualinstruments-com
tags:
- Company
- Virtual Instruments
- Data Acquisition
- Instrumentation
- Cloud Services
website: https://virtualinstruments.com
---
