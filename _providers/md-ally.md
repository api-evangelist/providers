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
  href: https://artifacts.apis.io/md-ally/security/md-ally-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/md-ally-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/md-ally/security/md-ally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/md-ally-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mdally.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdally.com/privacy-terms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mdally.com/privacy-terms/
- group: operate
  title: ''
  type: Support
  url: https://mdally.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://mdally.com/faqs/
- group: start
  title: ''
  type: Login
  url: https://allynet.mdally.com/
- group: company
  title: ''
  type: Website
  url: https://mdally.com/
- group: commercial
  href: https://artifacts.apis.io/md-ally/terms/md-ally-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/md-ally-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/md-ally/privacy/md-ally-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/md-ally-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/md-ally/compliance/md-ally-compliance.yml
  title: ''
  type: Attestations
  url: compliance/md-ally-compliance.yml
- group: other
  href: https://artifacts.apis.io/md-ally/eligibility/md-ally-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/md-ally-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/md-ally/data-license/md-ally-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/md-ally-data-license.yml
created: '2026-07-17'
description: MD Ally is a New York-based digital health company that integrates telehealth into the 911 emergency response system. Its platform lets emergency dispatchers route low-acuity, non-emergency callers to a virtual care tier, connecting patients with telehealth clinicians, in-network resources, and social services instead of dispatching EMS or defaulting to an emergency-room visit. MD Ally works with public safety agencies and payers to expand traditional two-tier dispatch models, reduce unnecessary ambulance transports and ER visits, and improve patient navigation. Backed by General Catalyst and Techstars.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/md-ally.png
layout: provider
modified: '2026-07-20'
name: Md Ally
nav: Providers
network: true
overview: 'Md Ally is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Emergency Services.


  Md Ally''s developer surface includes support and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/md-ally/md-ally-2026-08-07T172248.png
security:
- kind: domain-security
  name: Md Ally Domain Security
  slug: md-ally-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: trust-center
  name: Md Ally Trust Center
  slug: md-ally-trust-center
  summary_line: SOC 2, HIPAA
slug: md-ally
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Emergency Services
- Public Safety
- Compliance
website: https://mdally.com/
---
