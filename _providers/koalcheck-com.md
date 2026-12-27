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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/koalcheck-com/plans/koalcheck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koalcheck-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/koalcheck-com/hosts/koalcheck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koalcheck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koalcheck-com/vendors/koalcheck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koalcheck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koalcheck.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koalcheck.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://koalcheck.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/koalcheck-com/security/koalcheck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koalcheck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koalcheck.com/
coverage:
  checked: '2026-11-13'
  detail: The provider's documentation pages are rendered via JavaScript and no machine‑readable spec (OpenAPI/GraphQL/etc.) was found.
  evidence:
  - status: 200
    url: https://www.koalcheck.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: KoalCheck provides AI‑enhanced US equity research tools, offering analyst track‑record data, SEC/FINRA cross‑checked filings, and real‑time stock signal analytics. Users can access free daily queries and paid plans for higher quotas, with no login required for basic usage. The platform emphasizes honest, price‑verified track records and transparent methodology.
image: https://koalcheck.com/en/opengraph-image?d7ac4c211416d9ad
layout: provider
modified: '2026-11-13'
name: KoalCheck
nav: Providers
network: true
overview: 'KoalCheck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Equity Research, Analyst Track Record, Leaderboards, SEC Filings, and FINRA Filings.


  KoalCheck''s developer surface includes pricing and 7 more developer resources.'
plans:
- name: KoalCheck Plans Pricing
  plan_count: 2
  slug: koalcheck-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koalcheck-com/koalcheck-com-2026-12-08T223204.png
security:
- kind: domain-security
  name: KoalCheck Domain Security
  slug: koalcheck-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koalcheck-com
tags:
- Equity Research
- Analyst Track Record
- Leaderboards
- SEC Filings
- FINRA Filings
- Investment Tools
website: https://koalcheck.com/
---
