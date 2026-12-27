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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Linatora provides a video interview platform; no public machine‑readable API contract was found.
  name: Linatora API
  slug: linatora-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/linatora-com/security/linatora-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/linatora-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/linatora-com/llms/linatora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linatora-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/linatora-com/well-known/linatora-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linatora-com-security.txt
- group: auth
  href: https://artifacts.apis.io/linatora-com/well-known/linatora-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linatora-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/linatora-com/well-known/linatora-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linatora-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/linatora-com/well-known/linatora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linatora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linatora-com/hosts/linatora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linatora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linatora-com/vendors/linatora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linatora-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linatora-com/security/linatora-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linatora-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linatora-com/security/linatora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linatora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linatora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://linatora.com/async-interview-platform
- group: docs
  title: ''
  type: APIReference
  url: https://linatora.com/mcp-server-for-recruiters
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linatora.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite documentation links.
  evidence:
  - status: 404
    url: https://api.linatora.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Linatora streamlines candidate screening with async video interviews. MCP integration automates workflow, offering AI‑powered analysis to help employers find top talent faster. The platform enables candidates to record answers to common questions, supports multiple attempts per question, and provides recruiters with AI insights. Linatora aims to modernize hiring by reducing scheduling friction and improving candidate experience.
image: https://linatora.com/img/og-image.png
layout: provider
modified: '2026-11-17'
name: Linatora
nav: Providers
network: true
overview: 'Linatora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hiring, Video Interview, Async, Artificial Intelligence, and Recruiting.


  Linatora''s developer surface includes documentation, API reference, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 13.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linatora-com/linatora-com-2026-12-08T224744.png
security:
- kind: domain-security
  name: Linatora Domain Security
  slug: linatora-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Linatora Vulnerability Disclosure
  slug: linatora-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: linatora-com
tags:
- Hiring
- Video Interview
- Async
- Artificial Intelligence
- Recruiting
- Platform
website: https://linatora.com/
---
