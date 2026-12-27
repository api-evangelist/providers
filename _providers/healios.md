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
api_count: 1
apis:
- description: API reference for Healios services
  name: Healios API
  slug: healios-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/healios/hosts/healios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healios-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healios.co.jp/en//en/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.healios.co.jp/en/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.healios.co.jp/en/about/leadership/
- group: auth
  href: https://artifacts.apis.io/healios/security/healios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healios.co.jp/en/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://www.healios.co.jp/openapi.json
  - status: 404
    url: https://api.co.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Healios K.K. is a biotechnology company focused on developing and supplying induced pluripotent stem cell (iPSC) regenerative medicine products. Their mission is to expand the possibilities for curing diseases and improve quality of life through advanced regenerative therapies. The company operates primarily in Japan and provides information about its research, product pipeline, and collaborations on its corporate website.
image: https://www.healios.co.jp/wp/wp-content/themes/healios/common/image/share.jpg
layout: provider
modified: '2026-12-03'
name: Healios
nav: Providers
network: true
overview: Healios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Regenerative Medicine, iPSC, Healthcare, and Japan.
random_paper: 21
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 7.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Healios Domain Security
  slug: healios-domain-security
  summary_line: TLSv1.2 · DMARC
slug: healios
tags:
- Biotechnology
- Regenerative Medicine
- iPSC
- Healthcare
- Japan
website: https://www.healios.co.jp/en/
---
