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
  href: https://artifacts.apis.io/runlaminar-com/llms/runlaminar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runlaminar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/runlaminar-com/well-known/runlaminar-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runlaminar-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/runlaminar-com/well-known/runlaminar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runlaminar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runlaminar-com/hosts/runlaminar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runlaminar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runlaminar-com/vendors/runlaminar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runlaminar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runlaminar.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runlaminar.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://runlaminar.com/press/laminar-wins-gold-2026-edison-award
- group: auth
  href: https://artifacts.apis.io/runlaminar-com/security/runlaminar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runlaminar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runlaminar.com/
- group: company
  title: ''
  type: Blog
  url: https://runlaminar.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://runlaminar.com/laminar-value-calculator
- group: commercial
  href: https://artifacts.apis.io/runlaminar-com/terms/runlaminar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runlaminar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runlaminar-com/privacy/runlaminar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runlaminar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runlaminar-com/eligibility/runlaminar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runlaminar-com-eligibility.yml
coverage:
  checked: '2026-10-24'
  detail: Laminar does not publish a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://runlaminar.com/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Laminar provides spectral sensor technology and AI-driven analytics for food, beverage, and CPG manufacturers. Their in‑line sensors enable real‑time monitoring of cleaning‑in‑place (CIP) processes, product changeovers, and overall line performance, helping factories reduce downtime, waste, and energy consumption while improving product quality.
image: https://cdn.prod.website-files.com/68ac6ec407f801964cfe3c2e/6a711646e90bbd42cda82534_Laminar%20Open%20Graph%20Image_Process%20Aware%20Autonomy.png
layout: provider
modified: '2026-10-24'
name: Laminar
nav: Providers
network: true
overview: 'Laminar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sensors, Artificial Intelligence, Manufacturing, and Food Tech.


  Laminar''s developer surface includes engineering blog, getting-started guide, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runlaminar-com/runlaminar-com-2026-11-03T142536.png
security:
- kind: domain-security
  name: Laminar Domain Security
  slug: runlaminar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runlaminar-com
tags:
- Company
- Sensors
- Artificial Intelligence
- Manufacturing
- Food Tech
- Consumer Packaged Goods
website: https://runlaminar.com/
---
