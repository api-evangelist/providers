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
  href: https://artifacts.apis.io/aurora-therapeutics/security/aurora-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurora-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auroratherapeutics.com
- group: company
  title: ''
  type: Careers
  url: https://www.auroratherapeutics.com/careers
- group: company
  title: ''
  type: News
  url: https://www.auroratherapeutics.com/news
- group: company
  title: ''
  type: About
  url: https://www.auroratherapeutics.com/about-us
created: '2026-07-17'
description: Aurora Therapeutics is a CRISPR gene-editing biotechnology company based in Cambridge, Massachusetts, developing scalable, personalized genetic medicines for rare diseases. Founded by gene-editing pioneers including Nobel laureate Jennifer Doudna and Fyodor Urnov and led by CEO Edward M. Kaye, the company uses an "umbrella" approach that bundles multiple rare disease-causing mutations under a single regulatory pathway, combining guide RNA design, AI-engineered editors, and delivery systems to correct mutations at scale. Backed by Menlo Ventures, Aurora is profiled in the API Evangelist network; as of this pass it publishes a corporate website and news surface but no public API, developer portal, SDK, or other technical/developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aurora-therapeutics.png
layout: provider
modified: '2026-07-18'
name: Aurora Therapeutics
nav: Providers
network: true
overview: 'Aurora Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Editing, CRISPR, and Rare Disease.


  Aurora Therapeutics'' developer surface includes product news and 4 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurora-therapeutics/aurora-therapeutics-2026-07-25T201759.png
security:
- kind: domain-security
  name: Aurora Therapeutics Domain Security
  slug: aurora-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aurora-therapeutics
tags:
- Company
- Biotechnology
- Gene Editing
- CRISPR
- Rare Disease
- Personalized Medicine
- Therapeutics
website: https://www.auroratherapeutics.com
---
