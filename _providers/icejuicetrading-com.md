---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/icejuicetrading-com/plans/icejuicetrading-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icejuicetrading-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/icejuicetrading-com/security/icejuicetrading-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/icejuicetrading-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/icejuicetrading-com/llms/icejuicetrading-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icejuicetrading-com-llms.txt
- group: other
  href: https://artifacts.apis.io/icejuicetrading-com/hosts/icejuicetrading-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icejuicetrading-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icejuicetrading.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icejuicetrading.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://icejuicetrading.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/icejuicetrading-com/security/icejuicetrading-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/icejuicetrading-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/icejuicetrading-com/security/icejuicetrading-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icejuicetrading-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://icejuicetrading.com/
coverage:
  checked: '2026-11-12'
  detail: The provider's public website offers HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://icejuicetrading.com/pricing.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Ice Juice Trading provides a no‑code platform that automates Alpaca brokerage accounts. Users can select from pre‑built trading strategies or design their own, set risk limits, and run paper‑trading before live deployment. The service offers tiered pricing, including a free tier, and emphasizes that it does not act as an investment adviser. It integrates with user‑provided broker API keys and offers AI‑assisted strategy building.
image: https://icejuicetrading.com/og-image.jpg
layout: provider
modified: '2026-11-11'
name: Ice Juice Trading
nav: Providers
network: true
overview: 'Ice Juice Trading is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, No-Code, Automation, and Alpaca.


  Ice Juice Trading''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Ice Juice Trading Plans Pricing
  plan_count: 4
  slug: icejuicetrading-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 20.6
      score: 23.9
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icejuicetrading-com/icejuicetrading-com-2026-12-08T215801.png
security:
- kind: domain-security
  name: Ice Juice Trading Domain Security
  slug: icejuicetrading-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Ice Juice Trading Vulnerability Disclosure
  slug: icejuicetrading-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: icejuicetrading-com
tags:
- Company
- Trading
- No-Code
- Automation
- Alpaca
website: https://icejuicetrading.com/
---
