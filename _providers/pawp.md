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
  href: https://artifacts.apis.io/pawp/security/pawp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pawp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pawp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pawp.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.pawp.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.pawp.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.pawp.com/onboarding/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pawp.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pawp.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/pawp/terms/pawp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pawp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pawp/privacy/pawp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pawp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pawp/eligibility/pawp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pawp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pawp/ai-preferences/pawp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pawp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pawp/data-license/pawp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pawp-data-license.yml
created: '2026-07-17'
description: Pawp is a veterinary telemedicine membership service that gives pet owners 24/7 access to licensed veterinary professionals via text, video, and phone. For a flat annual membership, members get unlimited on-demand consultations with vets, nurses, and technicians who each carry a minimum of five years of clinical experience, along with personalized care plans and follow-up guidance for both emergencies and routine questions. Pawp operates as a consumer mobile app (iOS and Android) with no public developer API, SDK, or partner integration surface. It was surfaced as a portfolio company of dcm-ventures and lux-capital and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pawp.png
layout: provider
modified: '2026-07-20'
name: Pawp
nav: Providers
network: true
overview: 'Pawp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Pets, Veterinary, and Telehealth.


  Pawp''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/pawp/pawp-2026-08-07T191612.png
security:
- kind: domain-security
  name: Pawp Domain Security
  slug: pawp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pawp
tags:
- Company
- Consumer
- Pets
- Veterinary
- Telehealth
- Health
- Insurance
website: https://www.pawp.com/
---
