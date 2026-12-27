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
  href: https://artifacts.apis.io/newleos-therapeutics/security/newleos-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newleos-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newleos.com/
- group: company
  title: ''
  type: Blog
  url: https://newleos.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newleos.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newleos.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/newleos-therapeutics/terms/newleos-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newleos-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newleos-therapeutics/privacy/newleos-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newleos-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newleos-therapeutics/eligibility/newleos-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newleos-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newleos-therapeutics/ai-preferences/newleos-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newleos-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newleos-therapeutics/data-license/newleos-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newleos-therapeutics-data-license.yml
created: '2026-07-17'
description: Newleos Therapeutics is a clinical-stage biotechnology company co-founded by Longwood Fund and seasoned CNS drug-development leaders, headquartered in Boston, Massachusetts. Its pipeline, licensed from Roche, develops oral small-molecule therapeutics targeting GABAA-gamma1, V1a, TAAR1 and GABAA-alpha5 mechanisms, with first- or best-in-class potential for general anxiety, social anxiety, substance use disorders, and cognitive impairment. Newleos is a pharmaceutical R&D company with no public developer or API product surface; this profile captures its corporate web presence for the API Evangelist network.
image: https://newleos.com/wp-content/uploads/ico-newleos.png
layout: provider
modified: '2026-07-20'
name: Newleos Therapeutics
nav: Providers
network: true
overview: 'Newleos Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Mental Health, and Neuroscience.


  Newleos Therapeutics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newleos-therapeutics/newleos-therapeutics-2026-08-07T185112.png
security:
- kind: domain-security
  name: Newleos Therapeutics Domain Security
  slug: newleos-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newleos-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Mental Health
- Neuroscience
- Clinical Trials
- Healthcare
website: https://newleos.com/
---
