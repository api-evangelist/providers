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
- group: company
  title: ''
  type: Website
  url: https://www.taxdoo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.taxdoo.com/de/preise/
- group: company
  title: ''
  type: Blog
  url: https://www.taxdoo.com/de/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taxdoo.com/de/datenschutzerklaerung/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.taxdoo.com/de/wissen/
- group: operate
  title: ''
  type: Support
  url: https://www.taxdoo.com/de/kontakt/
- group: auth
  href: https://artifacts.apis.io/taxdoo/security/taxdoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxdoo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/taxdoo/privacy/taxdoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taxdoo-privacy-policy.yml
created: '2026-07-17'
description: Taxdoo is a Hamburg-based fintech providing real-time e-commerce accounting software for online retailers and tax advisors. The platform automatically captures sales, fees, payments, invoices, and contracts across 50+ marketplaces, shop systems, and payment providers (Amazon, eBay, Kaufland, Shopify, JTL, PayPal, Stripe, Klarna, Mollie), reconciles them into GoBD-compliant, audit-ready financial data, performs AI-based invoice verification, and exports daily to DATEV. Integrations are delivered as managed no-code connectors; Taxdoo does not publish a public developer API, developer portal, or API reference. Backed by Accel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taxdoo.png
layout: provider
modified: '2026-07-21'
name: Taxdoo
nav: Providers
network: true
overview: 'Taxdoo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, E-Commerce, and Tax Compliance.


  Taxdoo''s developer surface includes pricing, engineering blog, support, and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taxdoo/taxdoo-2026-09-02T162626.png
security:
- kind: domain-security
  name: Taxdoo Domain Security
  slug: taxdoo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: taxdoo
tags:
- Company
- Fintech
- Accounting
- E-Commerce
- Tax Compliance
- VAT
- DATEV
- Payments Reconciliation
website: https://www.taxdoo.com/
---
