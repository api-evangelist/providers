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
  url: https://brbio.com
- group: company
  title: ''
  type: Blog
  url: https://brbio.com/category/press-release/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brbio.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitterroot-bio
- group: auth
  href: https://artifacts.apis.io/bitterroot-bio/security/bitterroot-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitterroot-bio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bitterroot-bio/terms/bitterroot-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitterroot-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitterroot-bio/privacy/bitterroot-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitterroot-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitterroot-bio/eligibility/bitterroot-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitterroot-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitterroot-bio/ai-preferences/bitterroot-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitterroot-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitterroot-bio/data-license/bitterroot-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitterroot-bio-data-license.yml
created: '2026-07-17'
description: Bitterroot Bio is a privately held, clinical-stage biotechnology company based in Palo Alto, California, pioneering the emerging field of cardio-immunology — the interplay between the immune system and cardiovascular disease. Its lead program, BRB-002, is a novel investigational immunomodulating protein therapy that targets CD47 to treat atherosclerotic cardiovascular disease (ASCVD) by acting on atherosclerotic plaque through the immunomodulation of macrophages, an approach distinct from current standards of care. Founded in 2021, the company is advancing BRB-002 through its MATADOR Phase 2a proof-of-concept study. Bitterroot Bio is a therapeutics developer and publishes no public developer API or programmatic surface; this profile captures its public web identity within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitterroot-bio.png
layout: provider
modified: '2026-07-18'
name: Bitterroot Bio
nav: Providers
network: true
overview: 'Bitterroot Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Cardiovascular, and Cardio-Immunology.


  Bitterroot Bio''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/bitterroot-bio/bitterroot-bio-2026-07-25T203215.png
security:
- kind: domain-security
  name: Bitterroot Bio Domain Security
  slug: bitterroot-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bitterroot-bio
tags:
- Company
- Life Sciences
- Biotechnology
- Cardiovascular
- Cardio-Immunology
- Pharmaceuticals
- Clinical Trials
- Drug Development
- Palo Alto
website: https://brbio.com
---
