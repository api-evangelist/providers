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
- group: other
  href: https://artifacts.apis.io/aware-super/hosts/aware-super-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aware-super-hosts.yml
- group: build
  href: https://artifacts.apis.io/aware-super/integrations/aware-super-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aware-super-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aware-super/vendors/aware-super-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aware-super-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://aware.com.au/member/learn/events/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://aware.com.au/employer/campaign/employer-onboarding-hub
- group: auth
  href: https://artifacts.apis.io/aware-super/security/aware-super-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aware-super-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aware.com.au/
- group: operate
  title: ''
  type: Support
  url: https://aware.com.au/member/contact-aware-super
- group: company
  title: ''
  type: Newsroom
  url: https://aware.com.au/member/about-us/newsroom
- group: auth
  title: ''
  type: Security
  url: https://aware.com.au/member/about-us/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aware.com.au/member/about-us/legal/conditions-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aware.com.au/member/about-us/legal/conditions-of-use/privacy-and-governance
- group: start
  title: ''
  type: SignUp
  url: https://aware.com.au/member/register
- group: start
  title: ''
  type: Login
  url: https://aware.com.au/member/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/awaresuper/
- group: commercial
  href: https://artifacts.apis.io/aware-super/terms/aware-super-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aware-super-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aware-super/eligibility/aware-super-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aware-super-eligibility.yml
created: '2026-10-22'
description: Aware Super is a leading Australian industry superannuation fund trusted by over 1.2 million members to help grow their retirement savings. Its site at aware.com.au serves members, employers and financial advisers with super accounts, retirement income products, investment options, financial advice and online member services. Surfaced via the API Evangelist harvest backlog (source australia-apidays-2026); no public developer portal or API documentation was found on its site.
image: https://aware.com.au/member.thumb.800.480.png
layout: provider
modified: '2026-10-22'
name: Aware Super
nav: Providers
network: true
overview: 'Aware Super is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Superannuation, Retirement, Financial Services, and Investment.


  Aware Super''s developer surface includes changelog, getting-started guide, support, signup flow, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aware-super/aware-super-2026-11-03T121430.png
security:
- kind: domain-security
  name: Aware Super Domain Security
  slug: aware-super-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aware-super
tags:
- Company
- Superannuation
- Retirement
- Financial Services
- Investment
- Australia
website: https://aware.com.au/
---
