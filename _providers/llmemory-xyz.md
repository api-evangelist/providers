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
api_count: 1
apis:
- description: LLMemory provides a local‑first chat‑memory platform with CLI and MCP tools.
  name: LLMemory API
  slug: llmemory-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/llmemory-xyz/llms/llmemory-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llmemory-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/llmemory-xyz/mcp/llmemory-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/llmemory-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/llmemory-xyz/hosts/llmemory-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmemory-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/llmemory-xyz/vendors/llmemory-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llmemory-xyz-vendors.yml
- group: build
  href: https://artifacts.apis.io/llmemory-xyz/packages/llmemory-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/llmemory-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/llmemory-xyz/packages/llmemory-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/llmemory-xyz-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.llmemory.xyz/cli/setup
- group: auth
  href: https://artifacts.apis.io/llmemory-xyz/security/llmemory-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmemory-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmemory.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.llmemory.xyz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmemory.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmemory.xyz/terms.html
coverage:
  checked: '2026-11-17'
  detail: Docs page returns HTML shell for OpenAPI URLs, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://docs.llmemory.xyz/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LLMemory is a local‑first chat‑memory platform that lets you save conversations across multiple AI assistants. It offers a browser extension, a CLI tool, and a web app (app.llmemory.xyz) to capture, sync (via your own Google Drive or GitHub), and export chats in open formats. The service does not store user data on its servers unless you enable sync, and it does not sell data or use it to train models.
image: https://llmemory.xyz/assets/og/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: LLMemory MCP Server
  slug: llmemory-xyz-mcp-yml
modified: '2026-11-17'
name: LLMemory
nav: Providers
network: true
overview: 'LLMemory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chat Storage, Browser Extension, and Privacy.


  LLMemory''s developer surface includes getting-started guide, documentation, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llmemory-xyz/llmemory-xyz-2026-12-08T225034.png
security:
- kind: domain-security
  name: LLMemory Domain Security
  slug: llmemory-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llmemory-xyz
tags:
- Chat Storage
- Browser Extension
- Privacy
website: https://llmemory.xyz/
---
