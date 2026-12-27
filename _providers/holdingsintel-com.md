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
api_count: 1
apis:
- description: HoldingsIntel combines SEC EDGAR filings with other disclosures to provide smart‑money intelligence.
  name: HoldingsIntel API
  slug: holdingsintel-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/holdingsintel-com/plans/holdingsintel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holdingsintel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/holdingsintel-com/llms/holdingsintel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holdingsintel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/holdingsintel-com/hosts/holdingsintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holdingsintel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/holdingsintel-com/vendors/holdingsintel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holdingsintel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/holdingsintel-com/security/holdingsintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holdingsintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.holdingsintel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.holdingsintel.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.holdingsintel.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.holdingsintel.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.holdingsintel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.holdingsintel.com/privacy
created: '2026-11-11'
description: HoldingsIntel combines SEC EDGAR filings (13F, Form 4, 13D/13G) with House and Senate STOCK Act disclosures into smart‑money intelligence for retail stock traders. It tracks what 563 funds (~89% of US 13F capital, $70.7T) are buying, plus insider, activist, and Congress trades, offering analytics from $19/mo.
image: https://www.holdingsintel.com/og-card-v2.png
layout: provider
modified: '2026-11-11'
name: HoldingsIntel
nav: Providers
network: true
overview: 'HoldingsIntel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Data, Analytics, and SEC.


  HoldingsIntel''s developer surface includes documentation, API reference, pricing, and 8 more developer resources.'
plans:
- name: HoldingsIntel Plans Pricing
  plan_count: 4
  slug: holdingsintel-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/holdingsintel-com/holdingsintel-com-2026-12-08T214848.png
security:
- kind: domain-security
  name: HoldingsIntel Domain Security
  slug: holdingsintel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holdingsintel-com
tags:
- Finance
- Investment
- Data
- Analytics
- SEC
website: https://www.holdingsintel.com/
---
