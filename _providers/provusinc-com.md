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
  href: https://artifacts.apis.io/provusinc-com/llms/provusinc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/provusinc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/provusinc-com/hosts/provusinc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/provusinc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/provusinc-com/vendors/provusinc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/provusinc-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://provus.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://provus.ai/blog/
- group: auth
  href: https://artifacts.apis.io/provusinc-com/security/provusinc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/provusinc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://provusinc.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://provusinc.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Provusinc, operating under the Provus brand, offers an Agentic AI Services Quoting Platform that streamlines product, subscription, and service deals. The platform provides tools for CPQ, unified commercial management, and enterprise quoting, targeting complex B2B sales workflows. It aims to accelerate sales cycles with AI-driven insights and integrated billing, pricing, and forecasting capabilities.
image: https://provus.ai/wp-content/uploads/2024/05/Homepage-Hero-Image.jpg
layout: provider
modified: '2026-10-22'
name: Provusinc
nav: Providers
network: true
overview: 'Provusinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CPQ, Enterprise, and Quoting.


  Provusinc''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/provusinc-com/provusinc-com-2026-11-03T141655.png
security:
- kind: domain-security
  name: Provusinc Domain Security
  slug: provusinc-com-domain-security
  summary_line: DMARC
slug: provusinc-com
tags:
- Company
- Artificial Intelligence
- CPQ
- Enterprise
- Quoting
website: https://provusinc.com
---
