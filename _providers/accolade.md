---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/accolade/security/accolade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accolade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accolade.com
- group: start
  title: ''
  type: Login
  url: https://member.accolade.com/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.accolade.com/?platform=web#/
- group: operate
  title: ''
  type: Support
  url: https://www.accolade.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accolade.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accolade.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/accolade/terms/accolade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accolade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accolade/privacy/accolade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accolade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accolade/eligibility/accolade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accolade-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/accolade/data-license/accolade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accolade-data-license.yml
created: '2026-07-17'
description: Accolade is a personalized healthcare and benefits navigation platform for employers and health plans. It pairs members with a care team of advocates, registered nurses, physicians, and mental-health specialists to help them understand their benefits, find in-network care, book appointments, and manage chronic and complex conditions. Accolade combines this human advocacy with virtual primary care, expert medical opinion, and mental-health services delivered through its member web and mobile apps. The company was surfaced as a portfolio company of a16z and added to the API Evangelist network. Accolade is a member-facing benefits platform and does not publish a public API, developer portal, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accolade.png
layout: provider
modified: '2026-07-17'
name: Accolade
nav: Providers
network: true
overview: 'Accolade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Benefits, Care Navigation, and Virtual Care.


  Accolade''s developer surface includes signup flow, support, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accolade/accolade-2026-07-25T181433.png
security:
- kind: domain-security
  name: Accolade Domain Security
  slug: accolade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: accolade
tags:
- Company
- Healthcare
- Health Benefits
- Care Navigation
- Virtual Care
- Employee Benefits
- Telehealth
- Digital Health
- Mental Health
website: https://www.accolade.com
---
