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
    markdown_negotiation: true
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.lucis.life
- group: start
  title: ''
  type: SignUp
  url: https://app.lucis.life/register
- group: start
  title: ''
  type: Login
  url: https://app.lucis.life/signin
- group: company
  title: ''
  type: Blog
  url: https://www.lucis.life/en/blog
- group: operate
  title: ''
  type: Support
  url: https://faq.lucis.life/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lucis.life/legal/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lucis.life/legal/en/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliance.lucis.life
- group: auth
  href: https://artifacts.apis.io/lucis/security/lucis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucis-domain-security.yml
- group: other
  href: https://artifacts.apis.io/lucis/privacy/lucis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucis/compliance/lucis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lucis-compliance.yml
created: '2026-07-17'
description: Lucis is a Paris-based, AI-powered preventative health platform (Y Combinator P25; backed by General Catalyst) that helps members understand their biology through comprehensive lab testing and personalised coaching. Members receive two annual lab assessments (blood, urine, and saliva) at 450+ partner labs across Europe, producing 110+ data points across 11 body systems — metabolic, cardiovascular, hormonal, nervous, and more — which an AI engine turns into personalised action plans spanning nutrition, supplementation, sleep, activity, and mental health. The platform ingests wearable data (Garmin, Withings, Oura, Strava; Apple Watch and Whoop coming soon) for ongoing monitoring. Lucis is a consumer health product; as of this profile it exposes a member web/mobile application and a compliance portal but publishes no public developer API surface.
image: https://www.lucis.life/assets/seo/lucis-opengraph-en.png
layout: provider
modified: '2026-07-20'
name: Lucis
nav: Providers
network: true
overview: 'Lucis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Preventative Health, Longevity, and Biomarkers.


  Lucis'' developer surface includes signup flow, engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.4
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucis/lucis-2026-07-25T225650.png
security:
- kind: domain-security
  name: Lucis Domain Security
  slug: lucis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lucis
tags:
- Company
- Health
- Preventative Health
- Longevity
- Biomarkers
- Blood Testing
- Wearables
- Artificial Intelligence
- Consumer Health
- Digital Health
website: https://www.lucis.life
---
