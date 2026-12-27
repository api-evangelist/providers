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
  href: https://artifacts.apis.io/yummy-future/llms/yummy-future-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yummy-future-llms.txt
- group: other
  href: https://artifacts.apis.io/yummy-future/hosts/yummy-future-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yummy-future-hosts.yml
- group: other
  href: https://artifacts.apis.io/yummy-future/vendors/yummy-future-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yummy-future-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yummy-future/security/yummy-future-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yummy-future-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yummy-future.com
- group: start
  title: ''
  type: Login
  url: https://yummy-future.com/account
- group: company
  title: ''
  type: Newsroom
  url: https://yummy-future.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yummy-future.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yummy-future.com/terms
- group: agent
  title: ''
  type: LLMsTxt
  url: https://yummy-future.com/llms.txt
- group: company
  title: ''
  type: Careers
  url: https://yummy-future.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yummy-future-inc
- group: other
  title: ''
  type: X
  url: https://x.com/yummy_future
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://yummy-future.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://yummy-future.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Yummy Future is a robot cafe operator and robotics hardware maker whose site, llms.txt and sitemap describe stores, the Future Max robot and in-house store software but publish no API, docs or developer program (/api, /docs, /developers all 404).
  evidence:
  - status: 200
    url: https://yummy-future.com/llms.txt
  - status: 404
    url: https://yummy-future.com/api
  - status: 404
    url: https://yummy-future.com/docs
  - status: 404
    url: https://yummy-future.com/developers
  - status: 200
    url: https://yummy-future.com/software
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Yummy Future Inc. builds robotic food and beverage systems and runs its own robot-staffed cafes. A robotic arm pulls espresso, whisks matcha and pours drinks at its Palo Alto, CA and Champaign, IL stores. The company sells and leases Future Max, an enterprise robotic drink platform for lobbies, HQs and campuses, and builds the store software (ordering, inventory, staffing, machine health, point of sale) behind it. It started in a UIUC robotics lab and is backed by Y Combinator. No public developer API is published.
image: https://yummy-future.com/assets/og/index.png
layout: provider
modified: '2026-12-24'
name: Yummy Future
nav: Providers
network: true
overview: Yummy Future is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Food and Beverage, Coffee, and Automation.
random_paper: 9
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yummy Future Domain Security
  slug: yummy-future-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: yummy-future
tags:
- Company
- Robotics
- Food and Beverage
- Coffee
- Automation
- Hardware
- Retail
website: https://yummy-future.com
---
