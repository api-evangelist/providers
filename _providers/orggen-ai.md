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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API reference page for OrgGen AI providing information about their services.
  name: Connexion API
  slug: connexion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/orggen-ai/llms/orggen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orggen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/orggen-ai/well-known/orggen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orggen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/orggen-ai/hosts/orggen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orggen-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/orggen-ai/security/orggen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orggen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orggen.ai/
coverage:
  checked: '2026-11-20'
  detail: API reference page renders a JavaScript SPA, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.orggen.ai/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: 'orggen-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.orggen.ai/images/og-image-en.png
layout: provider
modified: '2026-11-20'
name: OrgGen AI
nav: Providers
network: true
overview: OrgGen AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include decision queue, AI Agents, MCP Protocol, and Developer Tools.
random_paper: 21
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OrgGen AI Domain Security
  slug: orggen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orggen-ai
tags:
- decision queue
- AI Agents
- MCP Protocol
- Developer Tools
website: https://orggen.ai/
---
