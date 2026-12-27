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
  type: BlogRSS
  url: https://www.plooto.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/plooto/security/plooto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plooto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plooto.com/
- group: company
  title: ''
  type: Blog
  url: https://www.plooto.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://plooto.my.site.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plooto.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.plooto.com/plooto-security
- group: auth
  title: ''
  type: Compliance
  url: https://www.plooto.com/plooto-security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.plooto.com/product
- group: start
  title: ''
  type: Login
  url: https://app.plooto.com/
- group: agent
  href: https://artifacts.apis.io/plooto/llms/plooto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plooto-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plooto.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plooto.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/plooto
- group: commercial
  href: https://artifacts.apis.io/plooto/terms/plooto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plooto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plooto/privacy/plooto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plooto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plooto/compliance/plooto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plooto-compliance.yml
- group: other
  href: https://artifacts.apis.io/plooto/eligibility/plooto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plooto-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plooto/ai-preferences/plooto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plooto-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plooto/data-license/plooto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plooto-data-license.yml
created: '2026-07-24'
description: 'Plooto is a Toronto-based payments automation company (founded 2015 by Hamed Abbasi and Serguei Kloubkov) that helps small and medium businesses and accounting firms automate domestic and international accounts payable and accounts receivable. Its cloud platform unifies bill pay, approval workflows, supplier and customer payments, reconciliation, and reporting across Canadian EFT, US ACH, credit card, and cross-border rails, syncing two-way with QuickBooks Online, Xero, and NetSuite. Plooto is a licensed money services business in its home market of Canada, working with Tier 1 banks and processing partners. Its posture is integration-led rather than API-platform-led: money movement runs on a first-party backend gateway (api.plooto.com) that powers the app and its accounting connectors, but Plooto does not publish a public, self-serve developer portal, downloadable OpenAPI/Swagger specification, or public API reference. Partner and embedded access is arranged through a gated
  partner onboarding process, not open developer sign-up.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Plooto
nav: Providers
network: true
overview: 'Plooto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Canada, Accounts Payable, Accounts Receivable, and AP Automation.


  Plooto''s developer surface includes engineering blog, pricing, getting-started guide, and 17 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plooto/plooto-2026-09-02T151525.png
security:
- kind: domain-security
  name: Plooto Domain Security
  slug: plooto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: plooto
tags:
- Payments
- Canada
- Accounts Payable
- Accounts Receivable
- AP Automation
- AR Automation
- Bill Pay
- Money Transfer
- EFT
- ACH
- Cross-Border
- Small Business
website: https://www.plooto.com/
---
