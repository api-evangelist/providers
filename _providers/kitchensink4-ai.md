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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'A local stdio Model Context Protocol server for Microsoft PowerPoint (.pptx) decks: reading and auditing decks, editing text, notes and slides, converting SVG into native editable shapes with glued co'
  name: KitchenSink4PPT MCP Server
  slug: kitchensink4ppt-mcp-server
- description: 'A local stdio Model Context Protocol server for Microsoft Word (.docx) documents: live editing, citations, tables, footnotes, templates and tracked changes, with atomic validated saves. Installed with'
  name: KitchenSink4Word MCP Server
  slug: kitchensink4word-mcp-server
- description: A local stdio Model Context Protocol server for Microsoft Excel (.xlsx, .xlsm) workbooks that labels every value as freshly calculated, cached from the last save, or missing, and moves dependent refer
  name: KitchenSink4XL MCP Server
  slug: kitchensink4xl-mcp-server
- description: A local stdio browser-automation Model Context Protocol server that reads web pages compactly, extracts tables, lists and links, and captures screenshots and PDFs; it starts read-only and the clicking
  name: KitchenSink4Web MCP Server
  slug: kitchensink4web-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/kitchensink4-ai/plans/kitchensink4-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kitchensink4-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kitchensink4-ai/changelog/kitchensink4-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kitchensink4-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/kitchensink4-ai/conventions/kitchensink4-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kitchensink4-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kitchensink4-ai/errors/kitchensink4-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kitchensink4-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/kitchensink4-ai/llms/kitchensink4-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitchensink4-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kitchensink4-ai/mcp/kitchensink4-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kitchensink4-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/kitchensink4-ai/hosts/kitchensink4-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kitchensink4-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/kitchensink4-ai/integrations/kitchensink4-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kitchensink4-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kitchensink4-ai/vendors/kitchensink4-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kitchensink4-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/kitchensink4-ai/packages/kitchensink4-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/kitchensink4-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/kitchensink4-ai/packages/kitchensink4-ai-packages.yml
  title: ''
  type: Packages
  url: packages/kitchensink4-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/KitchenSink4AI/KitchenSink4PPT/releases
- group: auth
  href: https://artifacts.apis.io/kitchensink4-ai/security/kitchensink4-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitchensink4-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kitchensink4.ai/
- group: start
  title: ''
  type: Portal
  url: https://community.kitchensink4.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KitchenSink4AI
- group: commercial
  title: ''
  type: Pricing
  url: https://kitchensink4.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitchensink4.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kitchensink4.ai/terms-of-sale/
- group: operate
  title: ''
  type: Support
  url: https://kitchensink4.ai/contact/
- group: commercial
  title: ''
  type: License
  url: https://kitchensink4.ai/licenses/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kitchensink4.ai/privacy/
created: '2026-12-24'
description: 'KitchenSink4AI (a product line of Alvut Consulting, LLC, a United States company) builds Model Context Protocol servers that let an AI assistant work with Microsoft Word documents, Excel workbooks, PowerPoint decks and the open web: KitchenSink4Word, KitchenSink4XL, KitchenSink4PPT and KitchenSink4Web. The Community editions are free, open-source (AGPL-3.0) Python packages on PyPI that run locally over stdio and are listed in the MCP registry (io.github.KitchenSink4AI/kitchensink4ppt); KitchenSink4AI Business bundles the same tools under a yearly organization license priced by user band, with a guided Windows installer and email support. There is no hosted HTTP API.'
image: https://kitchensink4.ai/og-card.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 9 tools listed.
  name: KitchenSink4PPT
  slug: kitchensink4ppt
modified: '2026-12-24'
name: KitchenSink4AI
nav: Providers
network: true
overview: 'KitchenSink4AI is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Microsoft Office, and PowerPoint.


  KitchenSink4AI''s developer surface includes changelog, developer portal, pricing, support, and 18 more developer resources.'
plans:
- name: KitchenSink4AI Plans Pricing
  plan_count: 8
  slug: kitchensink4-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: KitchenSink4AI Rate Limits
  slug: kitchensink4-ai-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 25.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: KitchenSink4AI Domain Security
  slug: kitchensink4-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kitchensink4-ai
tags:
- Company
- MCP
- AI Agents
- Microsoft Office
- PowerPoint
- Word
- Excel
- Browser Automation
- Open Source
- Documents
website: https://kitchensink4.ai/
---
