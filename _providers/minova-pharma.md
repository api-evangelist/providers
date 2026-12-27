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
  href: https://artifacts.apis.io/minova-pharma/security/minova-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minova-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minovapharma.com
created: '2026-07-17'
description: Nanjing Minova Pharmaceutical Technology Co., Ltd. (南京迈诺威医药科技有限公司) is a drug-discovery and pharmaceutical R&D company founded in February 2021 and headquartered in Nanjing, China. The company focuses on the discovery, development, and industrialization of novel drugs for mental diseases and disfiguring (cosmetic/dermatological) diseases, operating in the consumer-pharmaceutical space as both a drug R&D house and supplier. Its stated capabilities span early drug discovery, compound/drug screening, and druggability (developability) research. Surfaced as a portfolio company of IDG Capital and added to the API Evangelist network. Minova Pharma publishes a corporate marketing website but exposes no public developer portal, API, SDK, or machine-readable interface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/minova-pharma.png
layout: provider
modified: '2026-07-20'
name: Minova Pharma
nav: Providers
network: true
overview: Minova Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmaceuticals, Drug Discovery, and Life Sciences.
random_paper: 8
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.01
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minova-pharma/minova-pharma-2026-08-07T173000.png
security:
- kind: domain-security
  name: Minova Pharma Domain Security
  slug: minova-pharma-domain-security
  summary_line: no transport/DNS hardening detected
slug: minova-pharma
tags:
- Company
- Healthcare
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Biotechnology
- China
- Research and Development
website: https://minovapharma.com
---
