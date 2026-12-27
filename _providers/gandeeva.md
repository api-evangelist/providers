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
  url: https://gandeeva.com
- group: company
  title: ''
  type: Blog
  url: https://gandeeva.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://gandeeva.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gandeeva.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gandeeva.com/privacy-statement-us/
- group: auth
  href: https://artifacts.apis.io/gandeeva/security/gandeeva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gandeeva-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gandeeva/terms/gandeeva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gandeeva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gandeeva/privacy/gandeeva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gandeeva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gandeeva/eligibility/gandeeva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gandeeva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gandeeva/ai-preferences/gandeeva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gandeeva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gandeeva/data-license/gandeeva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gandeeva-data-license.yml
created: '2026-07-17'
description: Gandeeva Therapeutics is a Vancouver, Canada-based precision-medicine and drug-discovery company that combines cryogenic electron microscopy (cryo-EM) with artificial intelligence and machine learning to visualize druggable transient protein-protein interactions at atomic resolution and design first-in-class molecular glues and engineered antibodies. Its structure-guided platform spans target prediction and validation (SPOTLIGHT), hit identification across virtual and fragment libraries (HYPERFOCUS), and cryo-EM-driven lead optimization (CRYO-CADD), with an oncology-focused pipeline of proximity-inducing small molecules. The company raised a $40M Series A and has run cryo-EM research collaborations with partners including Moderna and Zymeworks. Gandeeva is a private biotechnology company and does not publish a public developer API; this profile is maintained in the API Evangelist network as a company/portfolio record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gandeeva.png
layout: provider
modified: '2026-07-19'
name: Gandeeva
nav: Providers
network: true
overview: 'Gandeeva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Precision Medicine, and Cryo-EM.


  Gandeeva''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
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
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gandeeva/gandeeva-2026-07-25T215436.png
security:
- kind: domain-security
  name: Gandeeva Domain Security
  slug: gandeeva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gandeeva
tags:
- Company
- Biotechnology
- Drug Discovery
- Precision Medicine
- Cryo-EM
- Artificial Intelligence
- Machine Learning
- Structural Biology
- Oncology
- Molecular Glues
website: https://gandeeva.com
---
