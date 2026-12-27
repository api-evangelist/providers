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
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation and developer guides for RelayMCP, a personal AI assistant for WhatsApp.
  name: RelayMCP API
  slug: relaymcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/relaymcp-app/llms/relaymcp-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaymcp-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/relaymcp-app/well-known/relaymcp-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaymcp-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaymcp-app/hosts/relaymcp-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relaymcp-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/relaymcp-app/vendors/relaymcp-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relaymcp-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relaymcp-app/security/relaymcp-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaymcp-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaymcp.app/
- group: docs
  title: ''
  type: Documentation
  url: https://relaymcp.app/guides/
- group: company
  title: ''
  type: About
  url: https://relaymcp.app/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relaymcp.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relaymcp.app/terms
- group: operate
  title: ''
  type: Contact
  url: https://relaymcp.app/contact
coverage:
  checked: '2026-11-23'
  detail: Guides page provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC contracts.
  evidence:
  - status: 200
    url: https://relaymcp.app/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RelayMCP is a personal AI assistant for WhatsApp, built by Excelus Foodbev Pvt Ltd in Mumbai, India. It connects AI tools like Claude, ChatGPT, and Cursor to a user’s WhatsApp via a hosted MCP server, offering privacy‑first features such as encrypted storage, chat blocking, 72‑hour message retention, and optional send approval. The service is designed for individual and small‑business use, with safeguards against bulk messaging and spam.
image: https://relaymcp.app/og-image.png
layout: provider
modified: '2026-11-22'
name: RelayMCP
nav: Providers
network: true
overview: 'RelayMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, WhatsApp, Privacy, MCP, and Personal Assistant.


  RelayMCP''s developer surface includes documentation and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RelayMCP Domain Security
  slug: relaymcp-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: relaymcp-app
tags:
- Artificial Intelligence
- WhatsApp
- Privacy
- MCP
- Personal Assistant
website: https://relaymcp.app/
---
