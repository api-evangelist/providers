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
api_count: 1
apis:
- description: Programmatic and file-based integration surface for the Ascendant (AscendantFX) aPay cross-border payments platform, enabling straight-through processing of domestic and international payments from ER
  name: Ascendant Payments API
  slug: ascendant-payments-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ascendant.world/insights/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.ascendant.world
- group: start
  title: ''
  type: Login
  url: https://apay.ascendant.world/
- group: start
  title: ''
  type: SignUp
  url: https://www.ascendant.world/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.ascendant.world/insights
- group: operate
  title: ''
  type: Support
  url: https://www.ascendant.world/faqs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ascendant.world/compliance/#privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.ascendant.world/compliance/
- group: design
  href: https://artifacts.apis.io/ascendantfx-capital/conformance/ascendantfx-capital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ascendantfx-capital-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ascendantfx-capital/security/ascendantfx-capital-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ascendantfx-capital-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/ascendantfx-capital/llms/ascendantfx-capital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ascendantfx-capital-llms.txt
- group: other
  href: https://artifacts.apis.io/ascendantfx-capital/compliance/ascendantfx-capital-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ascendantfx-capital-compliance.yml
created: '2026-07-17'
description: AscendantFX Capital, now operating as Ascendant, is a global cross-border payments and foreign exchange platform serving businesses and financial institutions. Its aPay platform sends domestic and international payments across global ACH, wire, and local payment rails with competitive FX rates and built-in validation, complemented by FX risk management (forward contracts and multi-currency support), Payee Intelligence bank-detail validation, and Track 360 real-time payment tracking. Ascendant supports 130+ currencies across 200+ countries and territories for 3,000+ active customers, and integrates into finance and ERP stacks (NetSuite, QuickBooks, Microsoft Dynamics) via APIs and file-upload workflows. The company is regulated as an FCA Authorized Payments Institution (UK), a FinTRAC-registered and Retail Payments Activities Act payment services provider (Canada), and under US state money-transmitter licensing, and maintains SOC 1 & SOC 2 Type II and NYCRR 500 attestations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ascendantfx-capital.png
layout: provider
modified: '2026-10-06'
name: AscendantFX Capital
nav: Providers
network: true
overview: 'AscendantFX Capital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Foreign Exchange, and International Payments.


  AscendantFX Capital''s developer surface includes signup flow, engineering blog, support, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ascendantfx-capital/ascendantfx-capital-2026-07-25T201411.png
security:
- kind: domain-security
  name: AscendantFX Capital Domain Security
  slug: ascendantfx-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AscendantFX Capital Trust Center
  slug: ascendantfx-capital-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, 23 NYCRR 500
slug: ascendantfx-capital
tags:
- Company
- Payments
- Cross-Border Payments
- Foreign Exchange
- International Payments
- B2B Payments
- Financial Services
- Fintech
website: https://www.ascendant.world
---
