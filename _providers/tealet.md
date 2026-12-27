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
  url: https://tealet.com
- group: company
  title: ''
  type: Blog
  url: http://blog.tealet.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.tealet.com/rss
- group: company
  title: ''
  type: Newsletter
  url: https://tealet.com/newsletter
- group: start
  title: ''
  type: SignUp
  url: https://tealet.com/sign_up
- group: start
  title: ''
  type: Login
  url: https://tealet.com/log_in
- group: operate
  title: ''
  type: Support
  url: https://tealet.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://tealet.com/faq/wholesale
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tealet.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tealet.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/tealet/security/tealet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tealet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tealet/llms/tealet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tealet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tealet/terms/tealet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tealet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tealet/privacy/tealet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tealet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tealet/eligibility/tealet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tealet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tealet/data-license/tealet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tealet-data-license.yml
created: '2026-07-17'
description: Tealet is a wholesale tea marketplace that connects independent tea growers and family farms directly with retailers and businesses. Buyers browse, trace, and order specialty teas sourced from family farms and cooperatives across 8 countries and 15 growing regions, with grower profiles, farm videos, subscription ordering, and a wholesale request flow that emphasize transparency and direct trade from source to cup. Tealet originated in Hawaii and is backed by 500 Startups and Blue Startups. The company operates a consumer/B2B web storefront with account sign-up, newsletter, and blog; it does not currently publish a public developer API, documentation, SDKs, or an MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tealet.png
layout: provider
modified: '2026-07-21'
name: Tealet
nav: Providers
network: true
overview: 'Tealet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tea, Wholesale, Marketplace, and E-Commerce.


  Tealet''s developer surface includes engineering blog, signup flow, support, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tealet/tealet-2026-09-02T162648.png
security:
- kind: domain-security
  name: Tealet Domain Security
  slug: tealet-domain-security
  summary_line: TLSv1.2
slug: tealet
tags:
- Company
- Tea
- Wholesale
- Marketplace
- E-Commerce
- Food and Beverage
- Agriculture
- Direct Trade
- Specialty Tea
website: https://tealet.com
---
