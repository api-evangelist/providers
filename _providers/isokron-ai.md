---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio MCP server, run with npx -y @isokron/mcp-check serve, that lets coding agents grade an MCP server tools/list against the MCP specification 2026-07-28 and the Claude and ChatGPT directory r
  name: IsoKron MCP check (MCP server)
  slug: isokron-mcp-check
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/isokron-ai/plans/isokron-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/isokron-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/isokron-ai/cli/isokron-ai-cli.yml
  title: ''
  type: CLI
  url: cli/isokron-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/isokron-ai/changelog/isokron-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/isokron-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/isokron-ai/llms/isokron-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isokron-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/isokron-ai/well-known/isokron-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isokron-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/isokron-ai/well-known/isokron-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isokron-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/isokron-ai/hosts/isokron-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/isokron-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/isokron-ai/vendors/isokron-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/isokron-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/isokron-ai/packages/isokron-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/isokron-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/isokron-ai/packages/isokron-ai-packages.yml
  title: ''
  type: Packages
  url: packages/isokron-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://isokron.ai/security
- group: auth
  href: https://artifacts.apis.io/isokron-ai/security/isokron-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isokron-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/isokron-ai/security/isokron-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isokron-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isokron.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://isokron.ai/open-source
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/isokron-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://isokron.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://isokron.ai/research
- group: operate
  title: ''
  type: Support
  url: https://isokron.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://isokron.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://isokron.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://isokron.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://isokron.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://isokron.ai/llms.txt
created: '2026-12-24'
description: 'IsoKron (isokron.ai, a trading name of Stormhaven Enterprises LLC, an Arizona LLC founded in 2026) audits MCP (Model Context Protocol) servers for security and write-path correctness and rebuilds or builds MCP servers for safe writes at fixed prices. It publishes open-source tooling: the MIT-licensed IsoKron MCP check (a tools/list grader available in the browser, as the @isokron/mcp-check CLI, as a GitHub Action and as a local stdio MCP server listed in the official MCP Registry as io.github.isokron-ai/mcp-check), the MCP Write-Safety Requirements (MWS) with the mcp-writecheck CLI, and the kronicle-lite and sea-lite local MCP servers. IsoKron operates no hosted API.'
image: https://isokron.ai/opengraph-image
layout: provider
mcp_servers:
- description: IsoKron publishes its MCP servers only as local stdio packages; it runs no hosted MCP endpoint. The official MCP Registry lists io.github.isokron-ai/mcp-check (title 'IsoKron MCP check', versions 1.0.
  name: IsoKron MCP Server
  slug: mcp-check
modified: '2026-12-24'
name: IsoKron
nav: Providers
network: true
overview: 'IsoKron is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Security Audits, and Developer Tools.


  IsoKron''s developer surface includes CLI, changelog, documentation, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: IsoKron Plans Pricing
  plan_count: 8
  slug: isokron-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: IsoKron Rate Limits
  slug: isokron-ai-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IsoKron Domain Security
  slug: isokron-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IsoKron Vulnerability Disclosure
  slug: isokron-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: isokron-ai
tags:
- Company
- MCP
- AI Agents
- Security Audits
- Developer Tools
- Open Source
- CLI
website: https://isokron.ai/
---
