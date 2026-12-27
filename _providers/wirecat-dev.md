---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 7.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wirecat-dev/plans/wirecat-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wirecat-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/wirecat-dev/cli/wirecat-dev-cli.yml
  title: ''
  type: CLI
  url: cli/wirecat-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/wirecat-dev/changelog/wirecat-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wirecat-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wirecat-dev/security/wirecat-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wirecat-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wirecat-dev/lifecycle/wirecat-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wirecat-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/wirecat-dev/llms/wirecat-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wirecat-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/wirecat-dev/mcp/wirecat-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wirecat-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/wirecat-dev/hosts/wirecat-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wirecat-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/wirecat-dev/integrations/wirecat-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wirecat-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wirecat-dev/vendors/wirecat-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wirecat-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/wirecat-dev/packages/wirecat-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/wirecat-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/wirecat-dev/packages/wirecat-dev-packages.yml
  title: ''
  type: Packages
  url: packages/wirecat-dev-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://wirecat.dev/en/docs/security
- group: auth
  href: https://artifacts.apis.io/wirecat-dev/security/wirecat-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirecat-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wirecat.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://wirecat.dev/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://wirecat.dev/en/docs/installation
- group: company
  title: ''
  type: Blog
  url: https://wirecat.dev/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WireCatLabs
- group: operate
  title: ''
  type: Roadmap
  url: https://wirecat.dev/en/docs/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://wirecat.dev/en/docs/tg/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wirecat.dev/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wirecat.dev/en/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://wirecat.dev/en/download
- group: company
  title: ''
  type: About
  url: https://wirecat.dev/en/about
created: '2026-12-24'
description: WireCat is an open-source (Apache 2.0), local-first toolkit that connects AI agents such as Claude Code, Codex, Cursor and Gemini CLI to a person's own chats, mail, meetings, calls, CRM, documents, calendar and notes. It ships a command line tool and a local stdio MCP server per source (Telegram, WhatsApp, Slack, MAX, LinkedIn, email, Google Drive, Calendar and Meet, Zoom, Notion, Yandex Disk, Bitrix24, amoCRM, Attio, HubSpot, Asterisk, Linear, GitHub, WordPress, Obsidian), plus wcat, which searches them together, and the WireCat Desktop app. Data stays on the user's computer; WireCat runs no hosted API. The stub name "WireCat amo" came from its amoCRM MCP server entry in the MCP Registry.
image: https://wirecat.dev/og/en.png
layout: provider
mcp_servers:
- description: WireCat ships one local MCP server per tool (tg, max, wa, slk, mail, drive, gcal, zm, notion, ydisk, files, b24, amo, attio, hubspot, pbx, wordpress, linear, gthb, lnkd) plus wcat, which searches them
  name: WireCat MCP Server
  slug: wcat
modified: '2026-12-24'
name: WireCat
nav: Providers
network: true
overview: 'WireCat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, CLI, AI Agents, and Open Source.


  WireCat''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: WireCat Plans Pricing
  plan_count: 1
  slug: wirecat-dev-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WireCat Domain Security
  slug: wirecat-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WireCat Vulnerability Disclosure
  slug: wirecat-dev-vulnerability-disclosure
  summary_line: contact published
slug: wirecat-dev
tags:
- Company
- MCP
- CLI
- AI Agents
- Open Source
- Messaging
- Local-First
- Personal Data
website: https://wirecat.dev/
---
