---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/haven-connect/security/haven-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haven-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://havenconnect.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.havenconnect.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.havenconnect.com/
- group: operate
  title: ''
  type: Support
  url: https://support.havenconnect.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.havenconnect.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.havenconnect.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.havenconnect.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HavenConnect
- group: other
  href: https://artifacts.apis.io/haven-connect/privacy/haven-connect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haven-connect-privacy-policy.yml
created: '2026-07-17'
description: Haven Connect is an affordable-housing software company (founded 2014, San Jose, CA) that streamlines the affordable-housing application and waitlist process for both property managers and low-income applicants. Its web platform lets property managers publish waitlists, collect and screen online applications, and automate waitlist updates — eliminating paper forms and manual data entry — while giving applicants a single portal to find and apply for affordable housing. Haven Connect is a Techstars Impact portfolio company and has raised roughly $2.9M. It is a SaaS product company with no public developer API; this profile captures its public website, support, and commercial surfaces for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/haven-connect.png
layout: provider
modified: '2026-07-19'
name: Haven Connect
nav: Providers
network: true
overview: 'Haven Connect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Affordable Housing, Property Management, PropTech, and Real Estate.


  Haven Connect''s developer surface includes signup flow, support, pricing, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/haven-connect/haven-connect-2026-07-25T220802.png
security:
- kind: domain-security
  name: Haven Connect Domain Security
  slug: haven-connect-domain-security
  summary_line: TLSv1.3 · HSTS
slug: haven-connect
tags:
- Company
- Affordable Housing
- Property Management
- PropTech
- Real Estate
- Housing
- Waitlist Management
- Software-as-a-Service
website: https://havenconnect.com/
---
