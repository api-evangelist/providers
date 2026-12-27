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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/prodigy-research/hosts/prodigy-research-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prodigy-research-hosts.yml
- group: other
  href: https://artifacts.apis.io/prodigy-research/vendors/prodigy-research-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prodigy-research-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prodigy-research/security/prodigy-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodigy-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prodigy.markets
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prodigy.markets/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prodigy-markets
- group: company
  title: ''
  type: Twitter
  url: https://x.com/realProdigyCorp
- group: other
  title: ''
  type: Subprocessors
  url: https://prodigy.markets/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://prodigy.markets/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prodigy.markets/privacy/
coverage:
  checked: '2026-12-23'
  detail: prodigy.markets is a one-page company site for a proprietary AI trading lab with no docs, pricing, SDK or developer program; the only machine-readable contract observed is an unadvertised internal backend spec ("Prodigy AI Core", backend for the supertrader UI) on the inferred host api.prodigy.markets, which was deliberately not saved or exercised.
  evidence:
  - status: 200
    url: https://prodigy.markets
  - status: 404
    url: https://prodigy.markets/llms.txt
  - status: 200
    url: https://api.prodigy.markets/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Prodigy Research (Prodigy Research Corporation, a Delaware corporation) is a Y Combinator-backed AI research lab training a foundation model for quantitative trading, running a proprietary trading model and agent harness live in the financial markets. It trades its own capital and does not offer a public API, SDK or developer program; its public site is a company page with a contact route and a privacy policy.
image: https://prodigy.markets/opengraph-image.png?opengraph-image.0vn_9wzf8-.vh.png
layout: provider
modified: '2026-12-23'
name: Prodigy Research
nav: Providers
network: true
overview: Prodigy Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Quantitative Finance, Trading, and Foundation Models.
plans:
- name: Prodigy Research Plans Pricing
  plan_count: 0
  slug: prodigy-research-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Prodigy Research Rate Limits
  slug: prodigy-research-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 20.6
      score: 19.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prodigy Research Domain Security
  slug: prodigy-research-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prodigy-research
tags:
- Company
- Artificial Intelligence
- Quantitative Finance
- Trading
- Foundation Models
- Y Combinator
website: https://prodigy.markets
---
