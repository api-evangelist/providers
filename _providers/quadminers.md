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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/quadminers/well-known/quadminers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quadminers-well-known.yml
- group: other
  href: https://artifacts.apis.io/quadminers/hosts/quadminers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quadminers-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://quadminers.com/ja/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quadminers.com/en/privacy-policy-2/
- group: company
  title: ''
  type: Newsroom
  url: https://quadminers.com/en/news/
- group: company
  title: ''
  type: Blog
  url: https://quadminers.com/en/blog/
- group: auth
  href: https://artifacts.apis.io/quadminers/security/quadminers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quadminers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quadminers.com/en/
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.quadminers.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Quad Miners (operating as Quadminers) is a South Korean cybersecurity company offering an AI‑driven security observability platform. It provides network detection and response, blackbox network monitoring, and contextual data‑driven analytics to help advanced industries detect anomalies and investigate evidence. The firm also offers professional services, content updates, and solutions across manufacturing, healthcare, government, financial services, and defense sectors. Its platform captures end‑to‑end network traffic without loss, leveraging AI to generate actionable insights and explain decisions.
image: https://quadminers.com/wp-content/uploads/2025/03/site-image.png
layout: provider
modified: '2026-12-20'
name: Quadminers
nav: Providers
network: true
overview: 'Quadminers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Artificial Intelligence, Network-Detection, and South Korea.


  Quadminers'' developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quadminers Domain Security
  slug: quadminers-domain-security
  summary_line: TLSv1.3
slug: quadminers
tags:
- Company
- Cybersecurity
- Artificial Intelligence
- Network-Detection
- South Korea
website: https://quadminers.com/en/
---
