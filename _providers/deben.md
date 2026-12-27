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
- group: auth
  href: https://artifacts.apis.io/deben/security/deben-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deben-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deben.io
- group: company
  title: ''
  type: Blog
  url: https://deben.io/blogs
- group: company
  title: ''
  type: About
  url: https://deben.io/about-us
- group: operate
  title: ''
  type: Support
  url: https://deben.io/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.deben.io
- group: company
  title: ''
  type: Newsletter
  url: https://deben.io/newsletter-subscribe
- group: company
  title: ''
  type: Partners
  url: https://deben.io/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deben-tms/
created: '2026-07-17'
description: Deben is an AI-powered treasury and cash management platform for CFOs and finance teams, positioned as a cloud-native alternative to spreadsheets and legacy treasury management systems. The product covers cash management with centralized bank connectivity and multi-currency support, liquidity planning and forecasting, automated bank and payment reconciliation, payments, banking and ERP connectivity, multi-entity consolidation, and debt management, with an emphasis on real-time cash control and AI-driven forecasting. Deben targets finance teams in Saudi Arabia and the wider region, referencing Open Banking, and is backed by 500 Global. This profile was added to the API Evangelist network as a portfolio-lead stub; Deben does not currently publish a public API, developer portal, SDKs, or OpenAPI surface, so this record captures company identity and probed domain security only.
image: https://cdn.prod.website-files.com/6769f37592cb2cb018202358/67a755635a6096e3093c588e_Deben_Logo_Horizontal_White%2BAccent.svg
layout: provider
modified: '2026-07-18'
name: Deben
nav: Providers
network: true
overview: 'Deben is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Treasury Management, Cash Management, Financial Services, and Fintech.


  Deben''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deben/deben-2026-07-25T211517.png
security:
- kind: domain-security
  name: Deben Domain Security
  slug: deben-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deben
tags:
- Company
- Treasury Management
- Cash Management
- Financial Services
- Fintech
- Liquidity Planning
- Reconciliation
- Payments
- Open Banking
website: https://deben.io
---
