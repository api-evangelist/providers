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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/unest/security/unest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unest.co
- group: agent
  href: https://artifacts.apis.io/unest/well-known/unest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unest-well-known.yml
- group: agent
  href: https://artifacts.apis.io/unest/llms/unest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unest-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://unest.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unest.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unest.co/privacy
- group: company
  title: ''
  type: Blog
  url: https://unest.co/insights
- group: operate
  title: ''
  type: Support
  url: https://unest.co/faq
- group: start
  title: ''
  type: SignUp
  url: https://web.unest.co
- group: commercial
  href: https://artifacts.apis.io/unest/terms/unest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unest/privacy/unest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unest/eligibility/unest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unest/ai-preferences/unest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unest/data-license/unest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unest-data-license.yml
created: '2026-07-17'
description: UNest is a Los Angeles-based fintech app that helps parents and families save and invest for their children's futures through UTMA/UGMA custodial investment accounts, with brand rewards contributions, gifting, financial literacy content, and term life insurance offered through Ladder. UNest Advisers, LLC is an SEC-registered investment adviser, with brokerage through UNest Securities, LLC (FINRA/SIPC) and clearing through Apex Clearing. The company is a consumer mobile-app business and publishes no public developer API, though its site ships a real llms.txt. Surfaced as a 500 Global portfolio company in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unest.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.unest.co over HTTP.
  name: UNest MCP Server
  slug: unest
modified: '2026-07-21'
name: UNest
nav: Providers
network: true
overview: 'UNest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Custodial Accounts, and Savings.


  UNest''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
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
  previous_composite: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unest/unest-2026-09-02T164850.png
security:
- kind: domain-security
  name: UNest Domain Security
  slug: unest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unest
tags:
- Company
- Fintech
- Investing
- Custodial Accounts
- Savings
- Insurance
- Family Finance
website: https://unest.co
---
