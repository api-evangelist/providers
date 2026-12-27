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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/osmo/security/osmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.playosmo.com
- group: operate
  title: ''
  type: Support
  url: https://www.playosmo.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.playosmo.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.playosmo.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/osmo/terms/osmo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osmo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osmo/privacy/osmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osmo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/osmo/eligibility/osmo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/osmo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/osmo/data-license/osmo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/osmo-data-license.yml
created: '2026-07-17'
description: Osmo (Tangible Play) makes hands-on, screen-interactive learning games for iPad and Fire tablet that pair a physical reflector base placed over the device camera with digital games spanning math, coding, spelling, drawing, and problem-solving for children. Backed by Accel and GV, Osmo is a consumer educational-technology brand that sells hardware kits and companion apps direct to families and schools. As of this enrichment pass it does not publish a public developer API, SDK, or developer portal; this profile captures its public web identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osmo.png
layout: provider
modified: '2026-07-20'
name: Osmo
nav: Providers
network: true
overview: 'Osmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and Children.


  Osmo''s developer surface includes support and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osmo/osmo-2026-08-07T191014.png
security:
- kind: domain-security
  name: Osmo Domain Security
  slug: osmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: osmo
tags:
- Company
- Consumer
- Education
- EdTech
- Children
- Games
- Hardware
- Learning
website: https://www.playosmo.com
---
