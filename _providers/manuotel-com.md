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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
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


  Manu Otel''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.66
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
    developer_ergonomics: 2.4
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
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
