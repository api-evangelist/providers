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
  url: https://topkey.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.topkey.io
- group: company
  title: ''
  type: Blog
  url: https://topkey.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.topkey.io/users/sign_in
- group: operate
  title: ''
  type: Support
  url: mailto:support@topkey.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topkey.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topkey.io/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/topkey/llms/topkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topkey-llms.txt
- group: auth
  href: https://artifacts.apis.io/topkey/security/topkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topkey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/topkey/terms/topkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/topkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/topkey/privacy/topkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/topkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/topkey/eligibility/topkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/topkey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/topkey/ai-preferences/topkey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/topkey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/topkey/data-license/topkey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/topkey-data-license.yml
created: '2026-07-17'
description: TopKey is an AI-powered financial operating system purpose-built for professional short-term rental, vacation rental, and long-term rental property managers running 50-5,000+ units. It automates property-level and owner-level expense management, corporate and bring-your-own cards (BYOC), bill pay / AP, banking through partner banks (Thread Bank, Member FDIC), AI-assisted accounting, inventory, invoicing, work-order expense tracking, and revenue reconciliation. TopKey integrates deeply with property management systems (Guesty, Hostaway, OwnerRez, Streamline, Track, Hostfully) and accounting software (QuickBooks Online, Xero, Sage Intacct, Oracle NetSuite). Backed by a16z and Felicis. TopKey consumes partner APIs for its integrations but does not publish a public developer API or OpenAPI at this time; it ships a product help center and a machine-readable llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/topkey.png
layout: provider
modified: '2026-07-21'
name: TopKey
nav: Providers
network: true
overview: 'TopKey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Expense Management, Property Management, and Accounting.


  TopKey''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/topkey/topkey-2026-09-02T163920.png
security:
- kind: domain-security
  name: TopKey Domain Security
  slug: topkey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: topkey
tags:
- Company
- Fintech
- Expense Management
- Property Management
- Accounting
- Short-Term Rental
- Vacation Rentals
- Banking
- Bill Pay
- Corporate Cards
website: https://topkey.io
---
