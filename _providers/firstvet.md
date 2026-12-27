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
- group: company
  title: ''
  type: Website
  url: https://firstvet.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://firstvet.com/us/how-to-use-firstvet
- group: commercial
  title: ''
  type: Pricing
  url: https://firstvet.com/us/services-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://account.firstvet.com/us
- group: start
  title: ''
  type: Login
  url: https://auth.firstvet.com/us/
- group: operate
  title: ''
  type: Support
  url: https://firstvet.com/us/virtual-care-faq
- group: company
  title: ''
  type: Blog
  url: https://firstvet.com/us/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstvet.com/us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstvet.com/us/privacy-policy
- group: auth
  href: https://artifacts.apis.io/firstvet/security/firstvet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstvet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/firstvet/terms/firstvet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firstvet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firstvet/privacy/firstvet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firstvet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firstvet/eligibility/firstvet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firstvet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firstvet/ai-preferences/firstvet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firstvet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firstvet/data-license/firstvet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firstvet-data-license.yml
created: '2026-07-17'
description: FirstVet is a digital veterinary care company offering 24/7 online video consultations with licensed veterinarians for dogs, cats, and other pets. Founded in Sweden, FirstVet operates a consumer telehealth platform across Sweden, Norway, Denmark, Finland, Germany, the United Kingdom, and the United States, providing virtual vet appointments, healthy pet checkups, follow-up care, and triage guidance on whether a case needs an in-clinic referral. The company partners with pet insurers and employers to offer covered or subsidized access to its subscription-based virtual care. FirstVet is a portfolio company of Creandum. This profile is maintained in the API Evangelist network; FirstVet publishes no public developer API, SDKs, or API documentation as of this enrichment pass.
image: https://cms.firstvet.com/uploaded/images/articles/_1200x630_crop_center-center_82_none/Social-Shareable-Image_General.png?mtime=1634826439
layout: provider
modified: '2026-07-19'
name: FirstVet
nav: Providers
network: true
overview: 'FirstVet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Veterinary, Telehealth, and Pet Care.


  FirstVet''s developer surface includes getting-started guide, pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/firstvet/firstvet-2026-07-25T214622.png
security:
- kind: domain-security
  name: FirstVet Domain Security
  slug: firstvet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firstvet
tags:
- Company
- Consumer
- Veterinary
- Telehealth
- Pet Care
- Health
- Sweden
website: https://firstvet.com/
---
