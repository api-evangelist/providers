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
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kantox.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.kantox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kantox.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kantox
- group: company
  title: ''
  type: Blog
  url: https://www.kantox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.kantox.com/customer-service
- group: start
  title: ''
  type: Login
  url: https://app.kantox.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kantox.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kantox.com/website-terms-of-use-and-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kantox.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.kantox.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.kantox.com/security
- group: auth
  href: https://artifacts.apis.io/kantox/security/kantox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kantox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kantox/security/kantox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kantox-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kantox/llms/kantox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kantox-llms.txt
- group: other
  href: https://artifacts.apis.io/kantox/privacy/kantox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kantox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kantox/compliance/kantox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kantox-compliance.yml
created: '2026-07-17'
description: Kantox is a foreign-exchange (FX) risk management and Currency Management Automation software company, headquartered in London and Barcelona and part of BNP Paribas. Its flagship platform, Kantox Dynamic Hedging, automates the full pre-trade, trade and post-trade FX workflow — exposure collection, rules-based hedge execution, dynamic pricing with live mid-market rates across 130+ currencies, and end-to-end reporting. Companies connect their ERP, TMS or trading systems (SAP, Oracle, Microsoft Dynamics, NetSuite, 360T, FXall) to Kantox through a REST API or SFTP, using API calls and webhooks to submit forecasts, orders and invoices and to receive real-time FX and pricing updates. Kantox is authorised by the UK Financial Conduct Authority (FCA) and regulated by the Bank of Spain.
image: https://cdn.prod.website-files.com/64edc13853bc14e5e1b0aa0b/64edc30eb8df7487049d6bbb_webclip.png
layout: provider
modified: '2026-10-06'
name: Kantox
nav: Providers
network: true
overview: 'Kantox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Currency Management, Foreign Exchange, FX Risk Management, and Treasury.


  Kantox''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kantox/kantox-2026-07-25T223453.png
security:
- kind: domain-security
  name: Kantox Domain Security
  slug: kantox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kantox Vulnerability Disclosure
  slug: kantox-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Kantox Trust Center
  slug: kantox-trust-center
  summary_line: ISO 27001:2022, GDPR
slug: kantox
tags:
- Company
- Currency Management
- Foreign Exchange
- FX Risk Management
- Treasury
- Hedging
- Fintech
- Financial Services
- Payments
website: https://www.kantox.com/
---
