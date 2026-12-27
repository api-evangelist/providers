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
- group: auth
  href: https://artifacts.apis.io/newfront/security/newfront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newfront-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newfront.com
- group: company
  title: ''
  type: About
  url: https://www.newfront.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.newfront.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.newfront.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newfront.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newfront.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.newfront.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.newfront.com/security
- group: company
  title: ''
  type: Careers
  url: https://www.newfront.com/careers
- group: commercial
  href: https://artifacts.apis.io/newfront/terms/newfront-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newfront-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newfront/privacy/newfront-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newfront-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newfront/compliance/newfront-compliance.yml
  title: ''
  type: Attestations
  url: compliance/newfront-compliance.yml
- group: other
  href: https://artifacts.apis.io/newfront/eligibility/newfront-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newfront-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newfront/ai-preferences/newfront-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newfront-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newfront/data-license/newfront-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newfront-data-license.yml
created: '2026-07-17'
description: Newfront is a modern business insurance brokerage and technology company headquartered in San Francisco. It combines a traditional insurance brokerage (commercial business insurance, employee benefits, retirement services, and risk management) with a software platform that gives clients transparent data and analytics to understand and lower their total cost of risk. Formed from the merger of Newfront and ABD Insurance, the company serves technology, venture-backed, and enterprise clients across property and casualty, health and benefits, and personal lines. Backed by Index Ventures, Susa Ventures, and SV Angel. As of this enrichment pass Newfront exposes a client-facing web application (app.newfront.com) but publishes no public developer API, developer portal, or machine-readable API specification.
image: https://www.newfront.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Newfront
nav: Providers
network: true
overview: 'Newfront is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Employee Benefits.


  Newfront''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newfront/newfront-2026-08-07T185109.png
security:
- kind: domain-security
  name: Newfront Domain Security
  slug: newfront-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newfront
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Employee Benefits
- Risk Management
- Brokerage
- Retirement
website: https://www.newfront.com
---
