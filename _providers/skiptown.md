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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://skiptown.io/
- group: company
  title: ''
  type: Blog
  url: https://skiptown.io/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.skiptown.io/
- group: operate
  title: ''
  type: Support
  url: https://skiptown.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skiptown.io/legal-policies/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skiptown.io/legal-policies/terms-conditions/
- group: auth
  href: https://artifacts.apis.io/skiptown/security/skiptown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skiptown-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/skiptown/terms/skiptown-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skiptown-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skiptown/privacy/skiptown-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skiptown-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skiptown/eligibility/skiptown-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skiptown-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skiptown/data-license/skiptown-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skiptown-data-license.yml
created: '2026-07-17'
description: Skiptown is a modern pet-care company operating premium dog daycare, boarding, grooming, and walking services alongside its signature Dog Bar & Park — an indoor/outdoor social club where owners enjoy craft cocktails and coffee while dogs play off-leash. Backed by Techstars, Skiptown runs company-owned locations in Charlotte, Atlanta, and Denver and offers franchise expansion opportunities. Its consumer experience is delivered through a mobile app for booking, curbside dropoff, and daily photo updates. Skiptown does not currently publish a public API or developer platform; this profile captures its public web and security posture.
image: https://skiptown.io/wp-content/uploads/2025/10/social-graph-skiptown.webp
layout: provider
modified: '2026-07-21'
name: Skiptown
nav: Providers
network: true
overview: 'Skiptown is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Dog Daycare, Pet Services, and Consumer App.


  Skiptown''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skiptown/skiptown-2026-09-02T155740.png
security:
- kind: domain-security
  name: Skiptown Domain Security
  slug: skiptown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skiptown
tags:
- Company
- Pet Care
- Dog Daycare
- Pet Services
- Consumer App
- Franchise
- Techstars
website: https://skiptown.io/
---
