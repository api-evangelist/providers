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
- group: other
  href: https://artifacts.apis.io/stockline/hosts/stockline-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stockline-hosts.yml
- group: other
  href: https://artifacts.apis.io/stockline/vendors/stockline-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stockline-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stockline/security/stockline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockline.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockline.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stockline.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stocklineai/
- group: other
  title: ''
  type: X
  url: https://x.com/StocklineAI
coverage:
  checked: '2026-12-23'
  detail: stockline.ai is a two-page marketing site (home and book-a-demo) for an AI order-entry and ERP product for food wholesalers; /docs redirects to the homepage, there is no llms.txt or developer portal, robots.txt disallows /api/, and api.stockline.ai and app.stockline.ai answer only 403, so no public API or contract is offered.
  evidence:
  - status: 200
    url: https://stockline.ai/
  - status: 200
    url: https://stockline.ai/sitemap.xml
  - status: 307
    url: https://stockline.ai/docs
  - status: 404
    url: https://stockline.ai/llms.txt
  - status: 403
    url: https://api.stockline.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stockline is a Y Combinator (Summer 2025) startup building AI agents and an AI-native ERP for food wholesalers, distributors and producers. Its agents read customer orders arriving by WhatsApp, email, phone calls and voicemail, turn them into clean lines in the customer's ERP, and help with demand forecasting, purchasing, price lists and promotions. Stockline publishes no public API, developer documentation or machine-readable contract; its product is sold through demos.
image: https://stockline.ai/brand/stockline-social-share-1200x630.png
layout: provider
modified: '2026-12-23'
name: Stockline
nav: Providers
network: true
overview: Stockline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Food Supply Chain, Order Entry, Wholesale Distribution, and ERP.
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stockline Domain Security
  slug: stockline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stockline
tags:
- Artificial Intelligence
- Food Supply Chain
- Order Entry
- Wholesale Distribution
- ERP
- AI Agents
website: https://stockline.ai
---
