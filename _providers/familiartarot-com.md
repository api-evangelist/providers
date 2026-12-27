---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/familiartarot-com/llms/familiartarot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/familiartarot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/familiartarot-com/hosts/familiartarot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/familiartarot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/familiartarot-com/vendors/familiartarot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/familiartarot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/familiartarot-com/security/familiartarot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/familiartarot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://familiartarot.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://familiartarot.com/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Familiar Tarot provides AI‑driven tarot reading services that connect real tarot decks to large language model assistants such as Claude, ChatGPT, Grok, Perplexity, Gemini and others. Users can get free readings, explore card meanings, and use various spreads without signing up or paying. The platform offers multiple decks, including Rider‑Waite‑Smith and Tarot de Marseille, and integrates via MCP to allow AI agents to shuffle, draw, and interpret cards in real time.
image: https://familiartarot.com/opengraph-image
layout: provider
modified: '2026-11-07'
name: Familiar Tarot
nav: Providers
network: true
overview: Familiar Tarot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tarot, Reading, and MCP.
random_paper: 35
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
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
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Familiar Tarot Domain Security
  slug: familiartarot-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: familiartarot-com
tags:
- Company
- Artificial Intelligence
- Tarot
- Reading
- MCP
- Free
website: https://familiartarot.com/
---
