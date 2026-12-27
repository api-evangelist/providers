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
- description: API discovered at api.cassianetworks.com, OpenAPI spec is gated (requires authentication).
  name: Cassia Networks API
  slug: cassia-networks-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cassia-networks/hosts/cassia-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cassia-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/cassia-networks/vendors/cassia-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cassia-networks-vendors.yml
- group: operate
  title: ''
  type: Support
  url: http://www.cassianetworks.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cassianetworks.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.cassianetworks.com/log-in/
- group: company
  title: ''
  type: Blog
  url: https://www.cassianetworks.com/blog/
- group: auth
  href: https://artifacts.apis.io/cassia-networks/security/cassia-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cassia-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cassianetworks.com/
- group: other
  href: https://artifacts.apis.io/cassia-networks/privacy/cassia-networks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cassia-networks-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: OpenAPI spec at https://api.cassianetworks.com/openapi.json requires an access token.
  evidence:
  - status: 403
    url: https://api.cassianetworks.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-10-07'
description: Cassia Networks, founded in 2014, provides enterprise Bluetooth IoT products and solutions, including long‑range Bluetooth gateways, IoT access controllers, and network management software. Their patented technology enables reliable, scalable, and secure Bluetooth connectivity for industrial, digital health, education, and smart campus applications. Recognized with awards such as Best‑of‑CES 2016 and Bluetooth SIG Imagine Blue 2017, Cassia Networks serves a global customer base and offers comprehensive support, documentation, and developer resources.
layout: provider
modified: '2026-10-07'
name: Cassia Networks
nav: Providers
network: true
overview: 'Cassia Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Bluetooth, Enterprise, Connectivity, and Solutions.


  Cassia Networks'' developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cassia-networks/cassia-networks-2026-11-03T123454.png
security:
- kind: domain-security
  name: Cassia Networks Domain Security
  slug: cassia-networks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cassia-networks
tags:
- IoT
- Bluetooth
- Enterprise
- Connectivity
- Solutions
website: https://www.cassianetworks.com/
---
