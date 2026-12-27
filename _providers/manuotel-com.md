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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/manuotel-com/hosts/manuotel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manuotel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/manuotel-com/vendors/manuotel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manuotel-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ManuOtel
- group: company
  title: ''
  type: Blog
  url: https://manuotel.com/blog
- group: auth
  href: https://artifacts.apis.io/manuotel-com/security/manuotel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manuotel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manuotel.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/manuotel/opencode-mcp-bridge
coverage:
  checked: '2026-11-18'
  detail: OpenAPI endpoints returned HTML error pages and no machine‑readable spec was found.
  evidence:
  - status: 503
    url: https://api.manuotel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Manu Otel is an AI systems and agent development company founded by Emanuel‑Ionut Otel. Based in Cluj‑Napoca, Romania, the team builds end‑to‑end LLM solutions including agents, retrieval‑augmented generation, evaluation pipelines, observability, and backend infrastructure. Their platform leverages Python, FastAPI, Next.js, and cloud services to deliver scalable AI applications for enterprise clients. The site showcases projects, a blog, and an open‑source MCP bridge, highlighting expertise across robotics, aviation, voice AI, and enterprise software.
image: https://manuotel.com/social-card.jpg
layout: provider
modified: '2026-11-17'
name: Manu Otel
nav: Providers
network: true
overview: 'Manu Otel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Agents, and Open Source.


  Manu Otel''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.05
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 8.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/manuotel-com/manuotel-com-2026-12-08T225959.png
security:
- kind: domain-security
  name: Manu Otel Domain Security
  slug: manuotel-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: manuotel-com
tags:
- Company
- Artificial Intelligence
- LLM
- Agents
- Open Source
website: https://manuotel.com/
---
