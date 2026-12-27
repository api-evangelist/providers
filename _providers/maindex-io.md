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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A simple API for adding long-term memory to your LLM stack. Structured storage, semantic recall, and persistent context, not another vector database.
  name: LLM Memory API
  slug: llm-memory-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/maindex-io/llms/maindex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maindex-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/maindex-io/mcp/maindex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maindex-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/maindex-io/well-known/maindex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maindex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/maindex-io/hosts/maindex-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maindex-io-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://maindex.io/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maindex.io/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://maindex.io/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maindex.io/legal/privacy/
- group: start
  title: ''
  type: Login
  url: https://maindex.io/auth/login
- group: auth
  href: https://artifacts.apis.io/maindex-io/security/maindex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maindex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maindex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://maindex.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://maindex.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/maindex-io/terms/maindex-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maindex-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maindex-io/privacy/maindex-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maindex-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maindex-io/eligibility/maindex-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maindex-io-eligibility.yml
coverage:
  checked: '2026-10-30'
  detail: Docs at https://maindex.io/docs/ return a Swagger UI page but no OpenAPI/AsyncAPI/GraphQL spec is publicly accessible.
  evidence:
  - status: 404
    url: https://maindex.io/openapi.json
  - status: 401
    url: https://maindex.io/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Maindex provides a memory graph platform designed for both AI agents and human teams. It captures, stores, and organizes facts, code snippets, and contextual information in a structured, searchable graph. The service emphasizes provenance, accountability, and collaborative editing, allowing agents to read from and write to shared memory while humans can trust the source and history of each fact. Maindex aims to improve productivity and knowledge sharing across development teams and AI-powered workflows, offering APIs for integration and a web interface for exploration.
image: https://maindex.io/assets/images/logo-favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at maindex.io.
  name: maindex-io MCP Server
  slug: maindex-io-mcp-yml
modified: '2026-10-30'
name: maindex-io
nav: Providers
network: true
overview: 'maindex-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Knowledge Graph, and Collaboration.


  maindex-io''s developer surface includes support, documentation, pricing, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 20.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maindex-io/maindex-io-2026-11-03T135254.png
security:
- kind: domain-security
  name: maindex-io Domain Security
  slug: maindex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maindex-io
tags:
- Company
- Artificial Intelligence
- Memory
- Knowledge Graph
- Collaboration
- Productivity
website: https://maindex.io/
---
