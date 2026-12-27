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
  href: https://artifacts.apis.io/ankyra-therapeutics/security/ankyra-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ankyra-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ankyra-therapeutics/llms/ankyra-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ankyra-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://ankyratx.com
- group: company
  title: News
  type: Blog
  url: https://ankyratx.com/news/
- group: company
  title: ''
  type: Careers
  url: https://ankyratx.com/our-team/join-our-team/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ankyratx
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ankyratx
created: '2026-07-17'
description: Ankyra Therapeutics is a clinical-stage biotechnology company based in Cambridge, Massachusetts, developing "anchored" immunotherapies for cancer and immune-mediated diseases. Its proprietary platform tethers immune-modulating drugs to aluminum hydroxide so that treatment concentrates locally at the disease site, broadening the therapeutic window while reducing systemic toxicity and dosing frequency. The lead candidate, ANK-101, is an anchored IL-12 therapy in clinical evaluation for patients with advanced solid tumors. Ankyra is backed by investors including Google Ventures (GV), Mithril, Polaris Partners, Sands Capital, and Fidelity. The company publishes no public developer API, SDK, or technical platform; this profile exists in the API Evangelist network for discovery and enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ankyra-therapeutics.png
layout: provider
modified: '2026-07-18'
name: Ankyra Therapeutics
nav: Providers
network: true
overview: 'Ankyra Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Immunotherapy, and Oncology.


  Ankyra Therapeutics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 7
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
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ankyra-therapeutics/ankyra-therapeutics-2026-07-25T200256.png
security:
- kind: domain-security
  name: Ankyra Therapeutics Domain Security
  slug: ankyra-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ankyra-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Immunotherapy
- Oncology
- Cancer
- Clinical Stage
- Pharmaceuticals
website: https://ankyratx.com
---
