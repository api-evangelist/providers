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
  href: https://artifacts.apis.io/linkflow/hosts/linkflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkflow/vendors/linkflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linkflow/security/linkflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkflow.ai
coverage:
  checked: '2026-12-06'
  detail: The provider's website and API host return HTML pages but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract files.
  evidence:
  - status: 0
    url: https://api.linkflow.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Linkflow is an SEO and AI visibility agency focused on B2B SaaS companies. Their team of strategists helps grow pipeline through quality traffic, conversion rate optimization, and AI‑driven search strategies. They offer consulting, implementation, and ongoing optimization to improve organic reach and lead generation for technology businesses.
image: https://linkflow.ai/wp-content/themes/linkflow/img/favicon.webp
layout: provider
modified: '2026-12-05'
name: Linkflow
nav: Providers
network: true
overview: Linkflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, B2B, Marketing, and Software-as-a-Service.
random_paper: 30
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkflow/linkflow-2026-12-08T224833.png
security:
- kind: domain-security
  name: Linkflow Domain Security
  slug: linkflow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linkflow
tags:
- SEO
- Artificial Intelligence
- B2B
- Marketing
- Software-as-a-Service
website: https://linkflow.ai
---
