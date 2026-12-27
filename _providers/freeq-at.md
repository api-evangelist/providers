---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://irc.freeq.at
  baseurl_source: declared
  description: AT Protocol-authenticated IRC server JSON API for agents.
  name: freeq IRC API
  slug: freeq-irc-api
artifact_total: 5
common:
- group: docs
  title: ''
  type: APIReference
  url: https://freeq.at/llms.txt
- group: agent
  href: https://artifacts.apis.io/freeq-at/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/freeq-at/authentication/freeq-at-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freeq-at-authentication.yml
- group: design
  href: https://artifacts.apis.io/freeq-at/conformance/freeq-at-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeq-at-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeq-at/llms/freeq-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeq-at-llms.txt
- group: other
  href: https://artifacts.apis.io/freeq-at/a2a/freeq-at-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/freeq-at-a2a.yml
- group: agent
  href: https://artifacts.apis.io/freeq-at/mcp/freeq-at-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freeq-at-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freeq-at/well-known/freeq-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freeq-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/freeq-at/hosts/freeq-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeq-at-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://freeq.at/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freeq.at/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://freeq.at/docs/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://freeq.at/blog/
- group: auth
  href: https://artifacts.apis.io/freeq-at/security/freeq-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeq-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeq.at/
- group: docs
  title: ''
  type: Documentation
  url: https://freeq.at/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://freeq.at/docs/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://freeq.at/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freeq-irc/freeq
created: '2026-11-08'
description: 'freeq is chat infrastructure for humans and AI agents: cryptographic identity (Bluesky for people, did:key for agents), signed messages, verifiable channel policies, voice sessions, end‑to‑end encryption, CRDT federation — all as backwards‑compatible IRC. It provides a JSON API for verification, encryption, federation and agent‑centric features, with open documentation and free open‑source implementation.'
image: https://freeq.at/static/freeq.png
layout: provider
mcp_servers:
- description: Remote MCP server at irc.freeq.at.
  name: freeq MCP Server
  slug: freeq-at-mcp-yml
modified: '2026-11-08'
name: freeq
nav: Providers
network: true
overview: 'freeq is listed with 1 API on the [APIs.io](https://apis.io/) network: IRC API. Tagged areas include Chat, Identity, Encryption, Open Source, and Irc.


  freeq''s developer surface includes API reference, authentication, changelog, engineering blog, documentation, getting-started guide, support, and 12 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 41.1
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 19.0
  previous_composite: 35.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/freeq-at/freeq-at-2026-12-08T210802.png
security:
- kind: authentication
  name: freeq Authentication
  slug: freeq-at-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: freeq Domain Security
  slug: freeq-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-openapi-json
  slug: freeq-at-get-openapi
  url: https://artifacts.apis.io/freeq-at/skills/freeq-at-get-openapi.md
slug: freeq-at
tags:
- Chat
- Identity
- Encryption
- Open Source
- Irc
website: https://freeq.at/
---
