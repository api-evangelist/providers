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
- group: other
  href: https://artifacts.apis.io/infinity-pharmaceuticals/hosts/infinity-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinity-pharmaceuticals-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infinitypharma.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/infinity-pharmaceuticals/security/infinity-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinity-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.infinitypharma.com
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.infinitypharma.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Infinity Pharma is a Dutch biotechnology company focused on developing bioidentical hormone therapies and personalized genomics solutions. Based in Oldenzaal, the firm offers a range of hormone testing services, including estrogen, progesterone, testosterone, and specialized bioidentical hormone products. Their platform provides patient education, clinical testing, and a subscription newsletter, emphasizing scientific research and tailored treatment plans for hormonal health.
image: https://user-images.strikinglycdn.com/res/hrscywv4p/image/upload/c_limit,fl_lossy,h_630,w_1200,f_auto,q_auto/1427117/Infinity_Logo_Social_vq2zsu.jpg
layout: provider
modified: '2026-11-29'
name: Infinity Pharmaceuticals
nav: Providers
network: true
overview: Infinity Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Hormone Therapy, Genomics, and Patient Care.
random_paper: 29
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/infinity-pharmaceuticals/infinity-pharmaceuticals-2026-12-08T220453.png
security:
- kind: domain-security
  name: Infinity Pharmaceuticals Domain Security
  slug: infinity-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: infinity-pharmaceuticals
tags:
- Company
- Biotechnology
- Hormone Therapy
- Genomics
- Patient Care
website: https://www.infinitypharma.com
---
