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
- group: agent
  href: https://artifacts.apis.io/rarecyte/llms/rarecyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rarecyte-llms.txt
- group: other
  href: https://artifacts.apis.io/rarecyte/hosts/rarecyte-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rarecyte-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rarecyte.com/privacypolicy.html
- group: auth
  href: https://artifacts.apis.io/rarecyte/security/rarecyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rarecyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rarecyte.com/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.rarecyte.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RareCyte develops spatial proteomics and liquid biopsy platforms that enable high‑resolution, multiplexed imaging and molecular profiling of tissue samples. Their technologies support biomarker discovery, clinical trial testing, and custom assay development for biopharma and academic researchers. RareCyte offers services such as Orion™ imaging systems, CLIA‑certified laboratory workflows, and data analysis pipelines to accelerate precision medicine research.
image: https://rarecyte.com/wp-content/uploads/2025/08/orion-mini-bar-6.jpg
layout: provider
modified: '2026-12-20'
name: RareCyte
nav: Providers
network: true
overview: RareCyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial-Proteomics, Liquid Biopsy, Biotechnology, and Research Tools.
random_paper: 23
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RareCyte Domain Security
  slug: rarecyte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rarecyte
tags:
- Company
- Spatial-Proteomics
- Liquid Biopsy
- Biotechnology
- Research Tools
website: https://www.rarecyte.com/
---
