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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zageno/security/zageno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zageno-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://go.zageno.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://go.zageno.com/
- group: company
  title: ''
  type: Blog
  url: https://go.zageno.com/blog
- group: operate
  title: ''
  type: Support
  url: https://go.zageno.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://zageno.com/accounts/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.zageno.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go.zageno.com/terms-of-use
- group: company
  title: ''
  type: About
  url: https://go.zageno.com/about-us
- group: commercial
  href: https://artifacts.apis.io/zageno/terms/zageno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zageno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zageno/privacy/zageno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zageno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zageno/eligibility/zageno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zageno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zageno/ai-preferences/zageno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zageno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zageno/data-license/zageno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zageno-data-license.yml
created: '2026-07-17'
description: ZAGENO is a multi-supplier e-commerce marketplace and procurement platform for pharma and life-science R&D labs. It lets scientists search, compare, and order more than 50 million SKUs from over 6,000 global suppliers through a single consolidated catalog and checkout, with real-time availability, spend visibility, and automated approval workflows. ZAGENO connects into enterprise procure-to-pay and ERP systems (Coupa, SAP Ariba, Jaggaer, Procurify, NetSuite, QuickBooks and more) through a single PunchOut/cXML catalog integration rather than a public developer API. Founded in 2015 and headquartered in Cambridge, Massachusetts, it is backed by General Catalyst, Grazia Equity, and Capnamic Ventures.
image: https://production-lib.zageno.com/static/img/favicons/android-icon-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at zageno.com over HTTP.
  name: Zageno MCP Server
  slug: zageno
modified: '2026-10-06'
name: Zageno
nav: Providers
network: true
overview: 'Zageno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Procurement, Marketplace, and E-Commerce.


  Zageno''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zageno/zageno-2026-09-02T171437.png
security:
- kind: domain-security
  name: Zageno Domain Security
  slug: zageno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zageno
tags:
- Company
- Life Sciences
- Procurement
- Marketplace
- E-Commerce
- Lab Supplies
- Biotechnology
- Punchout
website: https://go.zageno.com/
---
