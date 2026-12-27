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
  url: https://getjones.com/feed/
- group: company
  title: ''
  type: Website
  url: https://getjones.com
- group: commercial
  title: ''
  type: Pricing
  url: https://getjones.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.getjones.com/signin/
- group: company
  title: ''
  type: Blog
  url: https://getjones.com/blog/
- group: operate
  title: ''
  type: Support
  url: mailto:help@getjones.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getjones.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getjones.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/jones/llms/jones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jones-llms.txt
- group: auth
  href: https://artifacts.apis.io/jones/security/jones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jones-domain-security.yml
- group: design
  href: https://artifacts.apis.io/jones/conformance/jones-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jones-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jones/conformance/jones-conformance.yml
  title: ''
  type: Compliance
  url: conformance/jones-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/jones/terms/jones-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jones-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jones/privacy/jones-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jones-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/jones/ai-preferences/jones-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jones-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jones/data-license/jones-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jones-data-license.yml
created: '2026-07-17'
description: 'Jones is a full-service SaaS platform purpose-built for insurance compliance in construction and commercial real estate, unifying Certificate of Insurance (COI) collection, deep insurance auditing, workflow automation, and a licensed brokerage in one platform. It pairs hundreds of insurance specialists with AI agents to review COIs and policies at enterprise scale, and is used by general contractors, construction managers, owner-operators, REITs, property management teams, and insurance brokers to manage compliance across large portfolios of subcontractors, vendors, and tenants. Jones offers two engagement models: Jones Software (self-managed) and Jones Operator (an AI-driven concierge that runs day-to-day insurance tasks). Reported scale: 40,000+ projects, 3 billion+ square feet, and 50 million+ insurance documents processed for 300+ industry leaders. Headquartered in New York, NY, Jones was surfaced as a portfolio company of 500 Global and Foundry Group.'
image: https://getjones.com/wp-content/uploads/uploads-3-0/24-sparkle.svg
layout: provider
modified: '2026-10-06'
name: Jones
nav: Providers
network: true
overview: 'Jones is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurance Compliance, Certificate of Insurance, and COI.


  Jones'' developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 16.6
      score: 11.3
      weight: 0.15
    base: 14.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jones/jones-2026-07-25T223239.png
security:
- kind: domain-security
  name: Jones Domain Security
  slug: jones-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: jones
tags:
- Company
- Insurance
- Insurance Compliance
- Certificate of Insurance
- COI
- Risk Management
- Construction
- Real Estate
- Property Management
- Insurtech
website: https://getjones.com
---
