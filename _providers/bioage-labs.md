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
  href: https://artifacts.apis.io/bioage-labs/security/bioage-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bioage-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bioagelabs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bioagelabs.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://ir.bioagelabs.com/news-events/press-releases
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bioage-labs/
- group: other
  href: https://artifacts.apis.io/bioage-labs/privacy/bioage-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bioage-labs-privacy-policy.yml
created: '2026-07-17'
description: BioAge Labs (Nasdaq ticker BIOA) is a clinical-stage biopharmaceutical company based in Emeryville, California, developing therapies that target the biology of human aging to treat metabolic diseases such as obesity and its related conditions. Its proprietary discovery platform mines longitudinal human multi-omics data to identify aging-related molecular pathways, which feed a therapeutic pipeline that includes BGE-102, an oral NLRP3 inhibitor aimed at chronic inflammation and cardiovascular risk, and an APJ (apelin receptor) agonist developed as an exercise mimetic for obesity. The company is backed by a16z and Redpoint Ventures and was added to the API Evangelist network as a portfolio-company profile. BioAge Labs publishes no public developer API, documentation, or SDK surface at this time; this profile captures its corporate and web-property identity plus a domain-security probe of its primary web host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bioage-labs.png
layout: provider
modified: '2026-07-18'
name: BioAge Labs
nav: Providers
network: true
overview: 'BioAge Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Longevity, and Aging.


  BioAge Labs'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bioage-labs/bioage-labs-2026-07-25T203023.png
security:
- kind: domain-security
  name: BioAge Labs Domain Security
  slug: bioage-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bioage-labs
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Longevity
- Aging
- Metabolic Disease
- Drug Discovery
- Obesity
- Healthcare
- Multiomics
website: https://bioagelabs.com/
---
