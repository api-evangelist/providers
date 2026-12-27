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
  href: https://artifacts.apis.io/trezy/plans/trezy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trezy-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.trezy.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.trezy.io/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trezy.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.trezy.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trezy.io/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://appv2.trezy.io/signup
- group: operate
  title: ''
  type: Support
  url: mailto:support@trezy.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trezy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trezy_io
- group: agent
  href: https://artifacts.apis.io/trezy/llms/trezy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trezy-llms.txt
- group: agent
  href: https://artifacts.apis.io/trezy/well-known/trezy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trezy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trezy/security/trezy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trezy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trezy/terms/trezy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trezy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trezy/eligibility/trezy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trezy-eligibility.yml
created: '2026-07-17'
description: Trezy is a Franco-Dutch fintech SaaS (Trezy SAS, founded 2021 in Paris by Quentin Lacointa) offering AI-driven cash flow management for small and medium businesses across Europe, the US, and Canada. It connects to 2,000+ banks via PSD2/Open Banking to deliver real-time cash position, automatic AI transaction categorization, 95%-accurate 12-month cash flow forecasting, real-time P&L, 27+ financial KPIs, supplier cost analysis, and OCR-based document management from a single platform starting at a free tier. Trezy also offers dedicated plans for external CFOs (DAF) and accounting firms, and integrates with QuickBooks Online and Pennylane. Backed by Seedcamp and Playfair Capital (with Kima Ventures and Discovery Ventures) in a €3M seed round. Trezy publishes an llms.txt corpus and an /.well-known/ai-plugin.json manifest but does not expose a public developer API.
image: https://www.trezy.io/images/Trezy-logo-black.svg
layout: provider
modified: '2026-07-21'
name: Trezy
nav: Providers
network: true
overview: 'Trezy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cash Flow Management, Financial Forecasting, and Treasury.


  Trezy''s developer surface includes documentation, pricing, engineering blog, signup flow, support, and 10 more developer resources.'
plans:
- name: Trezy Plans Pricing
  plan_count: 4
  slug: trezy-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.51
      facet: regulatory
      mean: 20.4
      score: 3.7
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trezy/trezy-2026-09-02T164219.png
security:
- kind: domain-security
  name: Trezy Domain Security
  slug: trezy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trezy
tags:
- Company
- Fintech
- Cash Flow Management
- Financial Forecasting
- Treasury
- Small Business
- Accounting
- Open Banking
- Artificial Intelligence
- France
website: https://www.trezy.io
---
