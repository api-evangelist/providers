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
  href: https://artifacts.apis.io/instacrops/llms/instacrops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instacrops-llms.txt
- group: other
  href: https://artifacts.apis.io/instacrops/hosts/instacrops-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instacrops-hosts.yml
- group: other
  href: https://artifacts.apis.io/instacrops/vendors/instacrops-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instacrops-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.instacrops.com/login
- group: auth
  href: https://artifacts.apis.io/instacrops/security/instacrops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instacrops-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.instacrops.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.instacrops.com/docs
coverage:
  checked: '2026-12-17'
  detail: The main website returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://www.instacrops.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Instacrops.AI provides smart agricultural solutions using AI-powered virtual agronomic assistants. It transforms agricultural data into actionable insights, helping farms optimize water usage, increase yields, and reduce resource waste. The platform offers real-time monitoring, predictive analytics, and automated recommendations for crop management, empowering growers to make data-driven decisions and improve sustainability across the agricultural value chain.
image: https://instacrops.com/uploads/meta-og.jpg
layout: provider
modified: '2026-12-17'
name: Instacrops
nav: Providers
network: true
overview: 'Instacrops is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Artificial Intelligence, Data Analytics, and Sustainability.


  Instacrops'' developer surface includes documentation and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.19
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Instacrops Domain Security
  slug: instacrops-domain-security
  summary_line: TLSv1.3 · DMARC
slug: instacrops
tags:
- Company
- Agriculture
- Artificial Intelligence
- Data Analytics
- Sustainability
website: https://www.instacrops.com
---
