---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WhyVault provides an MCP (Machine-Connected Platform) for agents to search, read, and write vault data. Documentation is at the reference page.
  name: WhyVault API
  slug: whyvault-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/whyvault-io/authentication/whyvault-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whyvault-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/whyvault-io/conformance/whyvault-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whyvault-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whyvault-io/llms/whyvault-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whyvault-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/whyvault-io/mcp/whyvault-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whyvault-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whyvault-io/well-known/whyvault-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whyvault-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/whyvault-io/hosts/whyvault-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whyvault-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/whyvault-io/vendors/whyvault-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whyvault-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.whyvault.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://whyvault.io/docs/reference/mcp-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://whyvault.io/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/whyvault-io/security/whyvault-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whyvault-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whyvault.io/
- group: docs
  title: ''
  type: Documentation
  url: https://whyvault.io/docs
- group: company
  title: ''
  type: Blog
  url: https://whyvault.io/blog
- group: operate
  title: ''
  type: Support
  url: https://whyvault.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whyvault.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whyvault.io/terms
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://whyvault.io/docs/reference/mcp-tools
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WhyVault is a shared memory service that stores notes in plain Markdown for AI assistants such as Claude and ChatGPT. It lets users create a vault, connect their agents, and retrieve context without re‑explaining information, with version history and export to Obsidian. The service is hosted in Frankfurt and operated by Ohrlaf GmbH, offering a free tier and a paid Pro plan.
image: https://whyvault.io/og/en.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.whyvault.io.
  name: Ohrlaf GmbH MCP Server
  slug: whyvault-io-mcp-yml
modified: '2026-11-28'
name: Ohrlaf GmbH
nav: Providers
network: true
overview: 'Ohrlaf GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Assistant, Shared Memory, Markdown notes, and Version History.


  Ohrlaf GmbH''s developer surface includes authentication, API reference, getting-started guide, documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 23.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ohrlaf GmbH Authentication
  slug: whyvault-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ohrlaf GmbH Domain Security
  slug: whyvault-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whyvault-io
tags:
- AI Assistant
- Shared Memory
- Markdown notes
- Version History
website: https://whyvault.io/
---
