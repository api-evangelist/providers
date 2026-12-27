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
  href: https://artifacts.apis.io/sanderson-farms/security/sanderson-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanderson-farms-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sanderson-farms
- group: company
  title: Sanderson Farms Website
  type: Website
  url: https://www.sanderson-farms.com
- group: company
  title: Wayne-Sanderson Farms (successor company)
  type: Website
  url: https://waynesandersonfarms.com
- group: other
  title: Sanderson Farms Wikipedia
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Sanderson_Farms
- group: design
  href: https://artifacts.apis.io/sanderson-farms/vocabulary/sanderson-farms-vocabulary.yml
  title: Sanderson Farms Vocabulary
  type: Vocabulary
  url: vocabulary/sanderson-farms-vocabulary.yml
created: '2025-01-01'
description: Sanderson Farms was the third-largest poultry producer in the United States, producing over 13 million chickens per week before being acquired by a joint venture of Cargill and Continental Grain in 2022 to form Wayne-Sanderson Farms. Headquartered in Laurel, Mississippi, the company operated processing facilities across the southeastern United States and was a Fortune 1000 company. As a large-scale agricultural and food production enterprise, Sanderson Farms does not offer public developer APIs. The company focused on poultry processing, supply chain management, and food safety operations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sanderson-farms.png
layout: provider
modified: '2026-05-02'
name: Sanderson Farms
nav: Providers
network: true
overview: Sanderson Farms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Food Production, Fortune 1000, Poultry, and Supply Chain.
press:
- date: ''
  title: Several Wayne-Sanderson Farms team members ...
  url: https://www.facebook.com/WayneSandersonFarms/posts/several-wayne-sanderson-farms-team-members-recently-attended-the-2025-us-poultry/1186904313466735/
- date: ''
  title: TARGAN and Wayne-Sanderson Farms Announce ...
  url: https://www.targan.com/news/targan-and-wayne-sanderson-farms-announce-pioneering-commercial-collaboration
- date: ''
  title: SANDERSON FARMS BRAND DEBUTS INDUSTRY- ...
  url: https://www.prnewswire.com/news-releases/sanderson-farms-brand-debuts-industry-first-artificial-intelligence-chicken-chatbot-tool-302163363.html
- date: ''
  title: Wayne-Sanderson Farms and BinSentry partner on feed ...
  url: https://www.feedstuffs.com/agribusiness-news/wayne-sanderson-farms-and-binsentry-partner-on-feed-management
- date: ''
  title: Cargill and Continental Grain purchase Sanderson Farms ...
  url: https://www.wdam.com/2022/07/26/cargill-continental-grain-purchase-sanderson-farms-combine-with-wayne-farms/
random_paper: 35
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 6.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sanderson Farms Domain Security
  slug: sanderson-farms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sanderson-farms
tags:
- Agriculture
- Food Production
- Fortune 1000
- Poultry
- Supply Chain
website: https://www.sanderson-farms.com
---
