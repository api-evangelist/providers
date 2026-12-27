---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 7
  name: Crossmart Agentic Access
  operation_count: 139
  slug: crossmart-io-agentic-access
  summary_line: 139 operations · 78 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that gives AI agents tools for a seller's catalog, stock, stores, listings, orders, reports, AI suggestions and webhooks. Every tool calls the Cr
  name: Crossmart MCP Server
  slug: crossmart-mcp-server
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Activity API from Crossmart, for activity.
  name: Crossmart Activity API
  slug: crossmart-io-activity-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Agent proposals API from Crossmart, for agent proposals.
  name: Crossmart Agent proposals API
  slug: crossmart-io-agent-proposals-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Agent Worker API from Crossmart, for agent worker.
  name: Crossmart Agent Worker API
  slug: crossmart-io-agent-worker-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Agents API from Crossmart, for agents.
  name: Crossmart Agents API
  slug: crossmart-io-agents-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The AI API from Crossmart, for ai.
  name: Crossmart AI API
  slug: crossmart-io-ai-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Analytics API from Crossmart, for analytics.
  name: Crossmart Analytics API
  slug: crossmart-io-analytics-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The API keys API from Crossmart, for api keys.
  name: Crossmart API keys API
  slug: crossmart-io-api-keys-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Ask Crossmart API from Crossmart, for ask crossmart.
  name: Crossmart Ask Crossmart API
  slug: crossmart-io-ask-crossmart-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Attention API from Crossmart, for attention.
  name: Crossmart Attention API
  slug: crossmart-io-attention-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Billing API from Crossmart, for billing.
  name: Crossmart Billing API
  slug: crossmart-io-billing-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Catalog API from Crossmart, for catalog.
  name: Crossmart Catalog API
  slug: crossmart-io-catalog-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Channels API from Crossmart, for channels.
  name: Crossmart Channels API
  slug: crossmart-io-channels-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Events API from Crossmart, for events.
  name: Crossmart Events API
  slug: crossmart-io-events-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Getting started API from Crossmart, for getting started.
  name: Crossmart Getting started API
  slug: crossmart-io-getting-started-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Health API from Crossmart, for health.
  name: Crossmart Health API
  slug: crossmart-io-health-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Inventory API from Crossmart, for inventory.
  name: Crossmart Inventory API
  slug: crossmart-io-inventory-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Listings API from Crossmart, for listings.
  name: Crossmart Listings API
  slug: crossmart-io-listings-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Members API from Crossmart, for members.
  name: Crossmart Members API
  slug: crossmart-io-members-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Orders API from Crossmart, for orders.
  name: Crossmart Orders API
  slug: crossmart-io-orders-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Plans API from Crossmart, for plans.
  name: Crossmart Plans API
  slug: crossmart-io-plans-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Roles API from Crossmart, for roles.
  name: Crossmart Roles API
  slug: crossmart-io-roles-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Sandbox accounts API from Crossmart, for sandbox accounts.
  name: Crossmart Sandbox accounts API
  slug: crossmart-io-sandbox-accounts-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Suggestions API from Crossmart, for suggestions.
  name: Crossmart Suggestions API
  slug: crossmart-io-suggestions-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Webhooks API from Crossmart, for webhooks.
  name: Crossmart Webhooks API
  slug: crossmart-io-webhooks-api
- baseURL: https://api.crossmart.io
  baseurl_source: declared
  description: The Workspaces API from Crossmart, for workspaces.
  name: Crossmart Workspaces API
  slug: crossmart-io-workspaces-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/crossmart-io/agentic-access/crossmart-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crossmart-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crossmart-io/rate-limits/crossmart-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossmart-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crossmart-io/plans/crossmart-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossmart-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/rules/crossmart-io-rules.yml
  title: ''
  type: Spectral
  url: rules/crossmart-io-rules.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/json-ld/crossmart-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crossmart-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/crossmart-io/vocabulary/crossmart-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crossmart-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crossmart-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/data-model/crossmart-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossmart-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/crossmart-io/changelog/crossmart-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crossmart-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/conventions/crossmart-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crossmart-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/conventions/crossmart-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crossmart-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/crossmart-io/sandbox/crossmart-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crossmart-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/crossmart-io/crossmart/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/crossmart-io/security/crossmart-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crossmart-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/crossmart-io/lifecycle/crossmart-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crossmart-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/lifecycle/crossmart-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crossmart-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/errors/crossmart-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossmart-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crossmart-io/conformance/crossmart-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossmart-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/crossmart-io/mcp/crossmart-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/crossmart-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crossmart-io/mcp/crossmart-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crossmart-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/crossmart-io/hosts/crossmart-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crossmart-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/crossmart-io/integrations/crossmart-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/crossmart-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crossmart-io/vendors/crossmart-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/crossmart-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crossmart-io/authentication/crossmart-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crossmart-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crossmart-io/security/crossmart-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossmart-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crossmart.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crossmart-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/crossmart-io/crossmart
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/crossmart-io/crossmart/blob/main/docs/developers/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/crossmart-io/crossmart/blob/main/docs/developers/quickstart.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/crossmart-io/crossmart/blob/main/SUPPORT.md
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dWPQjnzWhf
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/crossmart-io/crossmart/releases
created: '2026-12-24'
description: 'Crossmart is an open-source (AGPL-3.0) multichannel e-commerce platform for sellers and their AI agents: it keeps one product catalog and one stock ledger and publishes them to every store a seller connects (Shopify, eBay, Google Merchant, Etsy, Falabella, Mercado Libre), syncing inventory and orders back. It can be self-hosted for free or used as the paid Crossmart Cloud. Developers work through a REST API with workspace API keys, TypeScript, Python and PHP SDKs generated from its OpenAPI, signed outgoing webhooks, an n8n node, a hosted MCP server that lets agents such as Claude and ChatGPT manage a catalog with seller approval, and an A2A agent card.'
image: https://avatars.githubusercontent.com/u/350830065?v=4
json_schemas:
- name: AgentProposalDto
  property_count: 18
  slug: crossmart-io-agent-proposal-dto
- name: BillingStatusDto
  property_count: 12
  slug: crossmart-io-billing-status-dto
- name: ChannelConnectionDto
  property_count: 21
  slug: crossmart-io-channel-connection-dto
- name: ListingEditorDto
  property_count: 18
  slug: crossmart-io-listing-editor-dto
- name: ProductChannelDto
  property_count: 8
  slug: crossmart-io-product-channel-dto
- name: WorkspaceDto
  property_count: 12
  slug: crossmart-io-workspace-dto
jsonld:
- class_count: 120
  name: Crossmart Io Context
  property_count: 185
  slug: crossmart-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.crossmart.io requiring OAuth; 41 tools listed.
  name: Crossmart MCP Server
  slug: crossmart-mcp-server
modified: '2026-12-24'
name: Crossmart
nav: Providers
network: true
overview: 'Crossmart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Activity API, Agent proposals API, Agent Worker API, and 23 more. Tagged areas include Company, E-Commerce, Multi-Channel, Inventory, and Marketplace.


  The Crossmart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crossmart''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, and 27 more developer resources.'
plans:
- name: Crossmart Plans Pricing
  plan_count: 5
  slug: crossmart-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: Crossmart Rate Limits
  slug: crossmart-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Crossmart API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 6
  slug: crossmart-io-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 51.2
    discoverability: 68.3
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Crossmart Authentication
  slug: crossmart-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Crossmart Domain Security
  slug: crossmart-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Crossmart Vulnerability Disclosure
  slug: crossmart-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: crossmart-adjust-stock
  slug: crossmart-io-adjust-stock
  url: https://artifacts.apis.io/crossmart-io/skills/crossmart-io-adjust-stock.md
- name: crossmart-publish-product-to-store
  slug: crossmart-io-publish-product-to-store
  url: https://artifacts.apis.io/crossmart-io/skills/crossmart-io-publish-product-to-store.md
- name: crossmart-webhook-endpoint
  slug: crossmart-io-webhook-endpoint
  url: https://artifacts.apis.io/crossmart-io/skills/crossmart-io-webhook-endpoint.md
slug: crossmart-io
tags:
- Company
- E-Commerce
- Multi-Channel
- Inventory
- Marketplace
- Product Catalog
- Open Source
- MCP
- AI Agents
- Shopify
- eBay
website: https://crossmart.io/
---
