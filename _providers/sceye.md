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
  href: https://artifacts.apis.io/sceye/hosts/sceye-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sceye-hosts.yml
- group: other
  href: https://artifacts.apis.io/sceye/vendors/sceye-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sceye-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sceye.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sceye.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://sceye.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://sceye.com/newsroom/blog/
- group: auth
  href: https://artifacts.apis.io/sceye/security/sceye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sceye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sceye.com
coverage:
  checked: '2026-12-24'
  detail: The public website provides only HTML pages with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://sceye.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sceye Inc. develops stratospheric platforms that provide broadband connectivity from high‑altitude airships, aiming to deliver resilient, low‑latency internet and earth‑observation services worldwide. The company’s offerings include SceyeBase, a persistent infrastructure platform, and SceyeCell, a telecom antenna system, both designed for rapid deployment and scalable coverage. Sceye collaborates with partners such as SoftBank to launch fleets of high‑altitude platforms, advancing both commercial connectivity and climate‑monitoring capabilities.
image: https://sceye.com/wp-content/uploads/2026/12/home-poster.jpg
layout: provider
modified: '2026-12-21'
name: Sceye
nav: Providers
network: true
overview: 'Sceye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stratospheric, Connectivity, Airship, and Satellite.


  Sceye''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sceye Domain Security
  slug: sceye-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sceye
tags:
- Company
- Stratospheric
- Connectivity
- Airship
- Satellite
website: https://www.sceye.com
---
