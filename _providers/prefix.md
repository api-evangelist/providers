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
  href: https://artifacts.apis.io/prefix/security/prefix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prefix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prefixinc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prefixinc.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prefixinc.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.prefixinc.com/#lead-form
- group: start
  title: ''
  type: Login
  url: http://member.prefixinc.com
- group: operate
  title: ''
  type: Support
  url: https://www.prefixinc.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prefixinc.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prefixinc.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/prefix/terms/prefix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prefix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prefix/privacy/prefix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prefix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prefix/eligibility/prefix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prefix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/prefix/data-license/prefix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prefix-data-license.yml
created: '2026-07-17'
description: PreFix is a Techstars-backed residential home-maintenance service company operating in Austin, Dallas, Houston, San Antonio, and Denver. For a flat monthly membership, homeowners get a dedicated neighborhood Home Manager who handles general repairs, twice-yearly 30-point preventive maintenance, HVAC, plumbing, carpentry, painting, appliance and garage-door work, and vetted contractor management through a single email, call, or text. Customers manage their homes through the HomeHub member portal. PreFix operates a consumer home-services business and does not publish a public developer API, developer portal, or machine-readable API surface; this profile is maintained in the API Evangelist network for company and demand-side intelligence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prefix.png
layout: provider
modified: '2026-07-20'
name: PreFix
nav: Providers
network: true
overview: 'PreFix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Home Maintenance, Property Management, and Consumer Services.


  PreFix''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 14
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
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
screenshot: https://apis.io/screenshots/prefix/prefix-2026-09-02T151932.png
security:
- kind: domain-security
  name: PreFix Domain Security
  slug: prefix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prefix
tags:
- Company
- Home Services
- Home Maintenance
- Property Management
- Consumer Services
- Techstars
- Real Estate
website: https://prefixinc.com/
---
