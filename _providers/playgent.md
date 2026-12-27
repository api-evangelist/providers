---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/playgent/hosts/playgent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playgent-hosts.yml
- group: other
  href: https://artifacts.apis.io/playgent/vendors/playgent-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playgent-vendors.yml
- group: auth
  href: https://artifacts.apis.io/playgent/security/playgent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playgent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useplaygent.com
- group: company
  title: ''
  type: Blog
  url: https://www.useplaygent.com/blog
coverage:
  checked: '2026-12-23'
  detail: Playgent's site offers its RL environments for finance only through a contact form and a Calendly intro call, publishes no docs, pricing or API reference (/docs and /pricing answer 404), and the only developer artifact found is its CTO's playgent PyPI SDK, which needs a PLAYGENT_API_KEY from an account dashboard.
  evidence:
  - status: 200
    url: https://www.useplaygent.com/
  - status: 200
    url: https://www.useplaygent.com/contact
  - status: 404
    url: https://www.useplaygent.com/docs
  - status: 404
    url: https://www.useplaygent.com/pricing
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: 'Playgent is a Y Combinator (Summer 2025) company in San Francisco that builds reinforcement-learning environments for finance: expert-curated investment banking, private equity and banking tasks, verification rubrics and simulated environments sold as post-training data for AI agents. Its Y Combinator profile describes the earlier product, sandbox environments for AI agents packaged as an MCP URL with mocked tool calls and OTel trace export, and its CTO publishes a playgent Python SDK for recording and replaying OpenAI agent traces. Access is by contact; no public API documentation is published.'
image: https://www.useplaygent.com/images/icondark.svg
layout: provider
modified: '2026-12-23'
name: Playgent
nav: Providers
network: true
overview: 'Playgent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Reinforcement Learning, and Finance.


  Playgent''s developer surface includes engineering blog and 4 more developer resources.'
plans:
- name: Playgent Plans Pricing
  plan_count: 0
  slug: playgent-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Playgent Rate Limits
  slug: playgent-rate-limits
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Playgent Domain Security
  slug: playgent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playgent
tags:
- Company
- Artificial Intelligence
- AI Agents
- Reinforcement Learning
- Finance
- Training Data
- Y Combinator
website: https://useplaygent.com
---
