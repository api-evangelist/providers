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
  type: Blog
  url: https://www.aurontx.com/news
- group: auth
  href: https://artifacts.apis.io/auron-therapeutics/security/auron-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auron-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aurontx.com
- group: company
  title: ''
  type: About
  url: https://www.aurontx.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aurontx.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aurontx.com/legal/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auron-therapeutics/
- group: commercial
  href: https://artifacts.apis.io/auron-therapeutics/terms/auron-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auron-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auron-therapeutics/privacy/auron-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auron-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auron-therapeutics/eligibility/auron-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auron-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auron-therapeutics/ai-preferences/auron-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auron-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/auron-therapeutics/data-license/auron-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auron-therapeutics-data-license.yml
created: '2026-07-17'
description: Auron Therapeutics is a clinical-stage biotechnology company headquartered in Newton, Massachusetts, developing therapies that target cell-state plasticity to address the underlying causes of disease across oncology and inflammatory disease indications. The company built the AURIGIN platform, which integrates multi-omic profiling and computational biology to map how cells change states and identify those states that can be therapeutically targeted. Auron was founded by Dr. Katharine Yen with co-founders Dr. Ross Levine, Dr. Eytan Stein, and Dr. Matthew Vander Heiden, a team drawing on experience from Agios Pharmaceuticals and its FDA-approved IDH inhibitor programs. It is backed by investors including Apollo, Arkin Bio, Casdin Capital, and DCVC Bio. As a therapeutics company Auron publishes no public developer API, documentation, or developer portal; this profile captures its corporate and legal web presence only.
image: https://www.aurontx.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Auron Therapeutics
nav: Providers
network: true
overview: 'Auron Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Drug Discovery.


  Auron Therapeutics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 11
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
screenshot: https://apis.io/screenshots/auron-therapeutics/auron-therapeutics-2026-07-25T201744.png
security:
- kind: domain-security
  name: Auron Therapeutics Domain Security
  slug: auron-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: auron-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Drug Discovery
- Computational Biology
- Life Sciences
- Multiomics
website: https://www.aurontx.com
---
