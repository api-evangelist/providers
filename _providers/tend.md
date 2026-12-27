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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.hellotend.com/
- group: company
  title: ''
  type: About
  url: https://www.hellotend.com/site/about
- group: company
  title: ''
  type: Blog
  url: https://www.hellotend.com/site/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hellotend.com/site/faqs
- group: start
  title: ''
  type: SignUp
  url: https://www.hellotend.com/booking/markets
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellotend.com/site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellotend.com/site/terms#privacy
- group: auth
  href: https://artifacts.apis.io/tend/security/tend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tend-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tend/well-known/tend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tend-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/tend/terms/tend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tend/privacy/tend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tend/eligibility/tend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tend/ai-preferences/tend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tend-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tend/data-license/tend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tend-data-license.yml
created: '2026-07-17'
description: Tend (Tend Dental) is a consumer dental-care company offering modern, judgment-free dentistry through a network of design-forward "studios" across New York City, Boston, Atlanta, Washington DC, Nashville and Connecticut. The brand pairs a soothing in-person studio experience and top-rated dentists with a fully online booking and patient-intake flow at hellotend.com. Services span preventive hygiene, family dental care, cosmetic dentistry, veneers, Invisalign and clear aligners, orthodontics, dental implants, endodontics, sedation and emergency care. Backed by GV and Redpoint Ventures. This is a consumer web/ booking business with no public developer API surface; the profile is enriched with identity, security-posture and discovery-probe artifacts only.
image: https://www.hellotend.com/images/3658/favicon.ico
layout: provider
modified: '2026-07-21'
name: Tend
nav: Providers
network: true
overview: 'Tend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Dental, Healthcare, and Consumer Health.


  Tend''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 11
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
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tend/tend-2026-09-02T163049.png
security:
- kind: domain-security
  name: Tend Domain Security
  slug: tend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tend
tags:
- Company
- Consumer
- Dental
- Healthcare
- Consumer Health
- Booking
- Local Services
website: https://www.hellotend.com/
---
