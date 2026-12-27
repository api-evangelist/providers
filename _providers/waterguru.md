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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WaterGuru provides smart pool monitoring solutions for consumers and businesses.
  name: WaterGuru API
  slug: waterguru-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/waterguru/llms/waterguru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waterguru-llms.txt
- group: agent
  href: https://artifacts.apis.io/waterguru/well-known/waterguru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waterguru-well-known.yml
- group: other
  href: https://artifacts.apis.io/waterguru/hosts/waterguru-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waterguru-hosts.yml
- group: other
  href: https://artifacts.apis.io/waterguru/vendors/waterguru-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waterguru-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://waterguru.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.waterguru.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waterguru.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://waterguru.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/waterguru/security/waterguru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waterguru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waterguru.com/
coverage:
  checked: '2026-12-25'
  detail: No public API specification was found on waterguru.com or b2b.waterguru.com despite developer pages being absent.
  evidence:
  - status: 200
    url: https://waterguru.com
  - status: 200
    url: https://b2b.waterguru.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: WaterGuru provides an automated smart pool water monitoring solution that continuously measures water quality parameters such as temperature, pH, chlorine, and turbidity. The system delivers daily insights and personalized in‑app recommendations to help pool owners maintain optimal water conditions, reduce chemical usage, and lower energy costs. It integrates with a mobile app and supports API access for developers to retrieve sensor data and manage devices.
image: https://cdn.shopify.com/s/files/1/0583/3513/3904/files/Gemini_Generated_Image_hpplahpplahpplah.jpg?v=1794409808
layout: provider
modified: '2026-12-25'
name: WaterGuru
nav: Providers
network: true
overview: 'WaterGuru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Water, IoT, Smart Home, Pool, and Monitoring.


  WaterGuru''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WaterGuru Domain Security
  slug: waterguru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: waterguru
tags:
- Water
- IoT
- Smart Home
- Pool
- Monitoring
website: https://waterguru.com/
---
