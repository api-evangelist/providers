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
  title: ''
  type: Security
  url: https://www.emirates.com/ae/english/information/cybersecurity/
- group: other
  href: https://artifacts.apis.io/emirates/vendors/emirates-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emirates-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emirates/security/emirates-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emirates-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emirates/security/emirates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emirates-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emirates.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.emirates.com/english/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emirates.com/english/information/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emirates.com/english/information/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.emirates.com/english/help/
- group: company
  title: ''
  type: Blog
  url: https://www.emirates.com/english/blog/
- group: commercial
  href: https://artifacts.apis.io/emirates/terms/emirates-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emirates-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emirates/privacy/emirates-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emirates-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emirates/eligibility/emirates-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emirates-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emirates/ai-preferences/emirates-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emirates-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emirates/data-license/emirates-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emirates-data-license.yml
created: '2026-09-22'
description: Emirates is a global airline based in Dubai, United Arab Emirates, offering passenger and cargo services to destinations worldwide. The airline is known for its modern fleet, premium cabin experience, and extensive network connecting six continents. It provides digital services such as flight booking, check‑in, flight status, and loyalty program management through its website and mobile apps.
layout: provider
modified: '2026-09-22'
name: Emirates
nav: Providers
network: true
overview: 'Emirates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Airlines, Travel, Aviation, and Dubai.


  Emirates'' developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emirates Domain Security
  slug: emirates-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Emirates Vulnerability Disclosure
  slug: emirates-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: emirates
tags:
- Company
- Airlines
- Travel
- Aviation
- Dubai
website: https://emirates.com/
---
