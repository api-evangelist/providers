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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/crux/security/crux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crux.com/
- group: company
  title: ''
  type: Blog
  url: https://www.crux.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.cruxclimate.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.crux.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crux.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crux.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.crux.com/security
- group: auth
  href: https://artifacts.apis.io/crux/security/crux-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crux-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/crux/terms/crux-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crux-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crux/privacy/crux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crux-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crux/compliance/crux-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crux-compliance.yml
- group: other
  href: https://artifacts.apis.io/crux/eligibility/crux-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crux-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crux/ai-preferences/crux-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crux-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crux/data-license/crux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crux-data-license.yml
created: '2026-07-17'
description: Crux is a capital platform for the clean economy, connecting clean energy and manufacturing developers with buyers, lenders, and investors. Its marketplace facilitates the sale of transferable clean energy tax credits created under the Inflation Reduction Act, alongside debt capital markets, tax equity, and preferred equity solutions and advisory services. Crux pairs a transaction platform and secure data room with market intelligence drawn from tens of billions of dollars in deal data, serving project developers, manufacturers, tax credit buyers, banks, tax advisors, and legal teams. The company is backed by Andreessen Horowitz (a16z) and was added to the API Evangelist network as a portfolio lead. Crux operates a customer application but does not publish a public developer API or OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crux.png
layout: provider
modified: '2026-07-18'
name: Crux
nav: Providers
network: true
overview: 'Crux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Climate Finance, Tax Credits, and Capital Markets.


  Crux''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 13.2
      score: 13.9
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crux/crux-2026-07-25T210824.png
security:
- kind: domain-security
  name: Crux Domain Security
  slug: crux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Crux Trust Center
  slug: crux-trust-center
  summary_line: SOC 2 Type 2
slug: crux
tags:
- Company
- Clean Energy
- Climate Finance
- Tax Credits
- Capital Markets
- Fintech
- Energy
- Marketplace
- Sustainability
website: https://www.crux.com/
---
