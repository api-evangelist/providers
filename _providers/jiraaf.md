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
  href: https://artifacts.apis.io/jiraaf/security/jiraaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jiraaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jiraaf.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jiraaf.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.jiraaf.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.jiraaf.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jiraaf.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jiraaf.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/jiraaf/terms/jiraaf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jiraaf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jiraaf/privacy/jiraaf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jiraaf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jiraaf/eligibility/jiraaf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jiraaf-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jiraaf/data-license/jiraaf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jiraaf-data-license.yml
created: '2026-07-17'
description: Jiraaf (Jiraaf Platform Private Limited, Bangalore, India) is an online fixed-income investment platform that lets retail investors discover, analyze, and invest in listed and secured bonds. Its curated product shelf spans listed corporate bonds, sovereign gold bonds, treasury bills, G-Secs and State Development Loans (SDLs), securitized debt instruments (SDIs), and fixed deposits, each surfaced with transparent yields, credit ratings, and a documented credit-evaluation process. Alongside the investing surface it publishes research reports, a bond analyser, a bond directory, a glossary, calculators, and educational content (Bond Gurukul webinars, blogs, and newsletters). Backed by Accel. Jiraaf is a consumer-facing web and mobile investing product and does not publish a public developer API; this profile captures its identity and public web properties for the API Evangelist network.
image: https://www.jiraaf.com/images/jiraaf-favicon.png
layout: provider
modified: '2026-07-19'
name: Jiraaf
nav: Providers
network: true
overview: 'Jiraaf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bonds, Fixed Income, and Investing.


  Jiraaf''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.82
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jiraaf/jiraaf-2026-07-25T223208.png
security:
- kind: domain-security
  name: Jiraaf Domain Security
  slug: jiraaf-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jiraaf
tags:
- Company
- Fintech
- Bonds
- Fixed Income
- Investing
- Wealth Management
- India
website: https://www.jiraaf.com/
---
