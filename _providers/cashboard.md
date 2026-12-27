---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cashboard/plans/cashboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cashboard-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cashboard/hosts/cashboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cashboard-hosts.yml
- group: build
  href: https://artifacts.apis.io/cashboard/packages/cashboard-packages.yml
  title: ''
  type: SDKs
  url: packages/cashboard-packages.yml
- group: build
  href: https://artifacts.apis.io/cashboard/packages/cashboard-packages.yml
  title: ''
  type: Packages
  url: packages/cashboard-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cashboard.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cashboard.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://cashboard.co/news
- group: auth
  href: https://artifacts.apis.io/cashboard/security/cashboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cashboard.co
coverage:
  checked: '2026-12-14'
  detail: OpenAPI endpoint returned HTML page, no machine‑readable spec found
  evidence:
  - status: 200
    url: https://app.cashboard.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cashboard is the collaborative planning tool for AI-native finance teams. It helps teams quickly build and manage their budgets by connecting to existing AI tools, aggregating data, and guiding each budget owner through their portion of the planning process. The platform emphasizes speed, collaboration, and AI-driven insights to streamline financial planning cycles for modern enterprises.
image: https://framerusercontent.com/images/QyyWmQUDb2aIcLeRWE5ZLOpXwI.png
layout: provider
modified: '2026-12-13'
name: Cashboard
nav: Providers
network: true
overview: 'Cashboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Budgeting, Artificial Intelligence, and Collaboration.


  Cashboard''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Cashboard Plans Pricing
  plan_count: 1
  slug: cashboard-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cashboard Domain Security
  slug: cashboard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cashboard
tags:
- Company
- Finance
- Budgeting
- Artificial Intelligence
- Collaboration
- Software-as-a-Service
website: https://cashboard.co
---
