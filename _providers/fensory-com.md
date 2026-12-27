---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- description: API for Fensory platform providing access to market data and trading operations for AI agents.
  name: Fensory API
  slug: fensory-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fensory-com/plans/fensory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fensory-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fensory-com/llms/fensory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fensory-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fensory-com/hosts/fensory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fensory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fensory-com/vendors/fensory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fensory-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fensory.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://fensory.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://fensory.com/insights/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://fensory.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://fensory.com/blog
- group: auth
  href: https://artifacts.apis.io/fensory-com/security/fensory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fensory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fensory-com/security/fensory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fensory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fensory.com/
coverage:
  checked: '2026-11-07'
  detail: Developer docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://fensory.com/insights/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Fensory provides a non‑custodial trading platform that enables AI agents to trade stocks, gold, treasuries and cryptocurrencies within set limits. The service is designed for autonomous AI assistants, offering secure, programmable access to financial markets without the ability to withdraw funds. It targets developers building AI‑driven financial tools, emphasizing safety, compliance, and ease of integration through APIs.
image: https://fensory.com/og-image.png
layout: provider
modified: '2026-11-07'
name: Fensory
nav: Providers
network: true
overview: 'Fensory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Trading, Non-custodial, and Automation.


  Fensory''s developer surface includes pricing, documentation, changelog, engineering blog, and 8 more developer resources.'
plans:
- name: Fensory Plans Pricing
  plan_count: 2
  slug: fensory-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 20.6
      score: 16.7
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 23.8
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fensory Domain Security
  slug: fensory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fensory Vulnerability Disclosure
  slug: fensory-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: fensory-com
tags:
- Artificial Intelligence
- Finance
- Trading
- Non-custodial
- Automation
website: https://fensory.com/
---
