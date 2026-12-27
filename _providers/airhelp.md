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
  href: https://artifacts.apis.io/airhelp/security/airhelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airhelp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airhelp.com/
- group: operate
  title: ''
  type: Support
  url: https://www.airhelp.com/en/help/
- group: company
  title: ''
  type: Blog
  url: https://www.airhelp.com/en/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airhelp.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airhelp.com/en/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://funnel.airhelp.com/claims/new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AirHelp
- group: commercial
  href: https://artifacts.apis.io/airhelp/terms/airhelp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airhelp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airhelp/privacy/airhelp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airhelp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airhelp/eligibility/airhelp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airhelp-eligibility.yml
created: '2026-07-17'
description: AirHelp is a passenger-rights platform that helps air travelers claim compensation for delayed, cancelled, and overbooked flights under regulations such as EU 261, UK 261, and similar laws worldwide. It handles the full claims process on a "no win, no fee" basis, managing paperwork, airline negotiations, and legal escalation on the passenger's behalf, and offers an AirHelp+ membership adding fast-track claims, flight-disruption assistance, and airport lounge access. AirHelp operates a consumer web funnel and mobile apps plus a network of travel-brand, corporate, and affiliate partnerships, but does not publish a public developer API, developer portal, or client SDKs; its GitHub organization hosts internal engineering tooling rather than API client libraries. This profile was seeded as a Y Combinator portfolio company and enriched by the API Evangelist pipeline from AirHelp's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airhelp.png
layout: provider
modified: '2026-07-17'
name: Airhelp
nav: Providers
network: true
overview: 'Airhelp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flight Compensation, Passenger Rights, and Consumer.


  Airhelp''s developer surface includes support, engineering blog, signup flow, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.1
  provenance: null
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
screenshot: https://apis.io/screenshots/airhelp/airhelp-2026-07-25T195425.png
security:
- kind: domain-security
  name: Airhelp Domain Security
  slug: airhelp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airhelp
tags:
- Company
- Travel
- Flight Compensation
- Passenger Rights
- Consumer
- Legal Tech
- Insurance
website: https://www.airhelp.com/
---
