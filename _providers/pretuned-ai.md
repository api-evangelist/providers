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
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Hosted remote MCP server for GoLegally Accounting: invoices, bills, contacts, products, payments, banking and reconciliation, tax resolution, warehouses and reports, exposed as MCP tools over streamab'
  name: GoLegally Accounting MCP
  slug: golegally-accounting-mcp
- description: 'Hosted remote MCP server for GoLegally Compliance: compliance obligations, engagements, notices, registrations and reminders, exposed as MCP tools over streamable HTTP, with publisher-written agent sk'
  name: GoLegally Compliance MCP
  slug: golegally-compliance-mcp
- description: 'Hosted remote MCP server for GoLegally CRM: contacts, companies, deals, tasks, notes and conversations, exposed as MCP tools over streamable HTTP, with publisher-written agent skills describing each t'
  name: GoLegally CRM MCP
  slug: golegally-crm-mcp
- description: 'Hosted remote MCP server for GoLegally FormEngine: forms, submissions, field values and themes, exposed as MCP tools over streamable HTTP, with publisher-written agent skills describing each tool grou'
  name: GoLegally Forms MCP
  slug: golegally-forms-mcp
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/pretuned-ai/llms/pretuned-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pretuned-ai-llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://pretuned.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pretuned.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pretuned.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pretuned.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/pretuned-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pretuned-ai/a2a/pretuned-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pretuned-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pretuned-ai/mcp/pretuned-ai-compliance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pretuned-ai-compliance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pretuned-ai/well-known/pretuned-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pretuned-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pretuned-ai/hosts/pretuned-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pretuned-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pretuned-ai/vendors/pretuned-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pretuned-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pretuned.ai/
- group: auth
  href: https://artifacts.apis.io/pretuned-ai/security/pretuned-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pretuned-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/golegally
- group: operate
  title: ''
  type: Support
  url: https://golegally.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://golegally.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://golegally.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.pretuned.ai/mcp
  - status: 401
    url: https://api.pretuned.ai/mcp/v1
  - status: 200
    url: https://pretuned.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: GoLegally is a business software suite published by Vadavision Private Limited covering accounting (invoices, bills, contacts, products, payments, banking reconciliation, tax and reports), compliance (obligations, engagements, notices, registrations and reminders), CRM (contacts, companies, deals, tasks, notes and conversations) and FormEngine forms. It exposes each product to AI assistants as a hosted remote MCP server, listed in the official MCP Registry under the io.github.golegally namespace and served from the Pretuned MCP hosting platform at *.mcp.pretuned.ai, with Claude, Cursor and Gemini plugin packages and publisher-written agent skills on GitHub. This record is keyed pretuned-ai because the registry remotes resolve to pretuned.ai.
image: https://raw.githubusercontent.com/golegally/accounting-mcp/main/assets/logo.png
layout: provider
mcp_servers:
- description: Compliance obligations, engagements, notices, registrations and reminders in GoLegally.
  name: GoLegally Compliance
  slug: golegally-compliance
- description: Contacts, companies, deals, tasks, notes and conversations in GoLegally CRM.
  name: GoLegally CRM
  slug: golegally-crm
- description: Forms, submissions, field values and themes in GoLegally FormEngine.
  name: GoLegally Forms
  slug: golegally-forms
- description: Invoices, bills, contacts, products, payments and reports in GoLegally Accounting.
  name: GoLegally Accounting
  slug: golegally-accounting
modified: '2026-12-24'
name: GoLegally
nav: Providers
network: true
overview: 'GoLegally is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Compliance, CRM, and Forms.


  GoLegally''s developer surface includes pricing, getting-started guide, documentation, API reference, support, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GoLegally Domain Security
  slug: pretuned-ai-domain-security
  summary_line: TLSv1.3
slug: pretuned-ai
tags:
- Company
- Accounting
- Compliance
- CRM
- Forms
- MCP
- Invoicing
- Bookkeeping
website: https://pretuned.ai/
---
