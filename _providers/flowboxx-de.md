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
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flowboxx-de/llms/flowboxx-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowboxx-de-llms.txt
- group: other
  href: https://artifacts.apis.io/flowboxx-de/a2a/flowboxx-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flowboxx-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/flowboxx-de/well-known/flowboxx-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowboxx-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowboxx-de/hosts/flowboxx-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowboxx-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/flowboxx-de/security/flowboxx-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowboxx-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowboxx.de/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flowboxx.de/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-08'
  detail: No public API discovered; the company provides web development services.
  evidence:
  - status: 404
    url: https://api.flowboxx.de/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: flowboxx builds and maintains websites for businesses, ensuring they stay up‑to‑date and are easily understood by Google and AI assistants. It serves companies, practices, and law firms in Germany, Austria, and Switzerland, helping them be found by customers and AI. The platform offers modern web design, SEO optimization, and continuous updates to keep online presence effective.
image: https://flowboxx.de/og/index.png
layout: provider
modified: '2026-11-08'
name: flowboxx
nav: Providers
network: true
overview: flowboxx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, SEO, AI Integration, German Market, and Small Business.
random_paper: 15
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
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
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowboxx-de/flowboxx-de-2026-12-08T210039.png
security:
- kind: domain-security
  name: flowboxx Domain Security
  slug: flowboxx-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flowboxx-de
tags:
- Web Development
- SEO
- AI Integration
- German Market
- Small Business
website: https://flowboxx.de/
---
