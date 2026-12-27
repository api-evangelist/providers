---
access_model:
  confidence: high
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets Claude, ChatGPT and other MCP clients search and read a Content Camel content library, answer questions from it with sources, open collections, create tra
  name: Content Camel MCP Server
  slug: content-camel-mcp-server
artifact_total: 10
asyncapis:
- description: ''
  name: Contentcamel Io Webhooks
  slug: contentcamel-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/contentcamel-io/plans/contentcamel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contentcamel-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/contentcamel-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/contentcamel-io/asyncapi/contentcamel-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contentcamel-io-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/contentcamel-io/authentication/contentcamel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contentcamel-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contentcamel-io/scopes/contentcamel-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contentcamel-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/contentcamel-io/llms/contentcamel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contentcamel-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/contentcamel-io/mcp/contentcamel-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contentcamel-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contentcamel-io/well-known/contentcamel-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contentcamel-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/contentcamel-io/hosts/contentcamel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/contentcamel-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/contentcamel-io/integrations/contentcamel-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/contentcamel-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/contentcamel-io/vendors/contentcamel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/contentcamel-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contentcamel-io/security/contentcamel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contentcamel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.contentcamel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://contentcamel.frontkb.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://contentcamel.frontkb.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://www.contentcamel.io/use-cases/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.contentcamel.io/categories/releases/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contentcamel.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.contentcamel.io/support/
- group: company
  title: ''
  type: Blog
  url: https://www.contentcamel.io/blog/
- group: build
  title: ''
  type: Integrations
  url: https://www.contentcamel.io/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.contentcamel.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.contentcamel.io/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.contentcamel.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Content-Camel
- group: other
  title: ''
  type: Subprocessors
  url: https://www.contentcamel.io/subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.contentcamel.io/privacy/
created: '2026-12-24'
description: 'Content Camel is a sales content management platform for B2B marketing and sales teams: a searchable content library, collections published as tracked prospect sites, a Chrome and Edge extension, playbooks, engagement analytics and HubSpot/Pipedrive CRM insights. It runs a remote MCP server at mcp.contentcamel.io with OAuth sign-in so Claude and ChatGPT can search the library, build prospect pages and report engagement, sends content alerts through webhooks, and offers REST API access on its Enterprise plan.'
image: https://www.contentcamel.io/img/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.contentcamel.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Content Camel MCP Server
  slug: io-contentcamel-content-camel
modified: '2026-12-24'
name: Content Camel
nav: Providers
network: true
overview: 'Content Camel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Enablement, Content Management, Sales Content, and MCP.


  The Content Camel catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Content Camel''s developer surface includes authentication, documentation, getting-started guide, changelog, pricing, support, engineering blog, and 20 more developer resources.'
plans:
- name: Content Camel Plans Pricing
  plan_count: 3
  slug: contentcamel-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Content Camel Rate Limits
  slug: contentcamel-io-rate-limits
scopes:
- name: Content Camel Scopes
  scope_count: 6
  slug: contentcamel-io-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 17.9
      score: 30.7
      weight: 0.15
    base: 42.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Content Camel Authentication
  slug: contentcamel-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Content Camel Domain Security
  slug: contentcamel-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: find-content-for-a-deal
  slug: contentcamel-io-find-content-for-a-deal
  url: https://artifacts.apis.io/contentcamel-io/skills/contentcamel-io-find-content-for-a-deal.md
- name: send-content-after-a-call
  slug: contentcamel-io-send-content-after-a-call
  url: https://artifacts.apis.io/contentcamel-io/skills/contentcamel-io-send-content-after-a-call.md
slug: contentcamel-io
tags:
- Company
- Sales Enablement
- Content Management
- Sales Content
- MCP
- Marketing
- CRM Integration
- AI Assistant
website: https://www.contentcamel.io/
---
