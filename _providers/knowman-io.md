---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 5
  name: KnowMan Agentic Access
  operation_count: 192
  slug: knowman-io-agentic-access
  summary_line: 192 operations · 122 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server at https://api.knowman.io/mcp (OAuth sign-in or API key) that lets agents search the knowledge base, read saved items, ask cited questions and save new links; also pu
  name: KnowMan MCP Server
  slug: knowman-mcp-server
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Multi-source RAG query endpoint (ADR-0037 §4.3)
  name: KnowMan Ask API
  slug: knowman-io-ask-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Authentication, session management, and API keys
  name: KnowMan Auth API
  slug: knowman-io-auth-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: RSS feed subscriptions
  name: KnowMan Feeds API
  slug: knowman-io-feeds-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Organize items into folders
  name: KnowMan Folders API
  slug: knowman-io-folders-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Text highlights and annotations
  name: KnowMan Highlights API
  slug: knowman-io-highlights-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Save, read, update, and delete articles
  name: KnowMan Items API
  slug: knowman-io-items-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: AI-extracted and user-created memories (ADR-0037)
  name: KnowMan Memories API
  slug: knowman-io-memories-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Private newsletter ingest address, sender management, and the relay endpoint
  name: KnowMan Newsletters API
  slug: knowman-io-newsletters-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: The Onboarding API from KnowMan, for onboarding.
  name: KnowMan Onboarding API
  slug: knowman-io-onboarding-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: My knowledge — wiki pages the user writes (D1 spec, migration 0082)
  name: KnowMan Pages API
  slug: knowman-io-pages-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: 'Projects: CRUD (flag-gated; Projects spec v5.5)'
  name: KnowMan Projects API
  slug: knowman-io-projects-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Full-text and semantic search
  name: KnowMan Search API
  slug: knowman-io-search-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: User-configured recurring automations and their run history
  name: KnowMan Skills API
  slug: knowman-io-skills-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Server-side tag/folder suggestions (Pro)
  name: KnowMan Suggestions API
  slug: knowman-io-suggestions-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Health checks and diagnostics
  name: KnowMan System API
  slug: knowman-io-system-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Organize items with tags
  name: KnowMan Tags API
  slug: knowman-io-tags-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: The Telemetry API from KnowMan, for telemetry.
  name: KnowMan Telemetry API
  slug: knowman-io-telemetry-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: The User Settings API from KnowMan, for user settings.
  name: KnowMan User Settings API
  slug: knowman-io-user-settings-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: Outbound webhook subscriptions (REST hooks) for automation platforms
  name: KnowMan Webhooks API
  slug: knowman-io-webhooks-api
- baseURL: https://api.knowman.io
  baseurl_source: declared
  description: ZeroTabs extension sync + public share links
  name: KnowMan Zero Tabs API
  slug: knowman-io-zerotabs-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/knowman-io/agentic-access/knowman-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowman-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/knowman-io/rate-limits/knowman-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knowman-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/knowman-io/plans/knowman-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knowman-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/rules/knowman-io-rules.yml
  title: ''
  type: Spectral
  url: rules/knowman-io-rules.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/json-ld/knowman-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/knowman-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/knowman-io/vocabulary/knowman-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/knowman-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/data-model/knowman-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knowman-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/knowman-io/cli/knowman-io-cli.yml
  title: ''
  type: CLI
  url: cli/knowman-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/knowman-io/changelog/knowman-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/knowman-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/conventions/knowman-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/knowman-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/conventions/knowman-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knowman-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.knowman.io/privacy-policy
- group: design
  href: https://artifacts.apis.io/knowman-io/lifecycle/knowman-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knowman-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/errors/knowman-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowman-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowman-io/conformance/knowman-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowman-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/knowman-io/overlays/knowman-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/knowman-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/knowman-io/llms/knowman-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowman-io-llms.txt
- group: build
  href: https://artifacts.apis.io/knowman-io/mcp/knowman-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/knowman-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/knowman-io/mcp/knowman-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/knowman-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knowman-io/well-known/knowman-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowman-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowman-io/hosts/knowman-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/knowman-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/knowman-io/integrations/knowman-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/knowman-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/knowman-io/vendors/knowman-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/knowman-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/knowman-io/packages/knowman-io-packages.yml
  title: ''
  type: SDKs
  url: packages/knowman-io-packages.yml
- group: build
  href: https://artifacts.apis.io/knowman-io/packages/knowman-io-packages.yml
  title: ''
  type: Packages
  url: packages/knowman-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.knowman.io/guides/cursor-memory
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.knowman.io\u003c/code\u003e\u003c/td\u003e\n\u003ctd\u003eKnowMan
- group: auth
  href: https://artifacts.apis.io/knowman-io/authentication/knowman-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knowman-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knowman-io/security/knowman-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knowman-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/knowman-io/security/knowman-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowman-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowman.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.knowman.io/agents
- group: company
  title: ''
  type: Blog
  url: https://www.knowman.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.knowman.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.knowman.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://www.knowman.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.knowman.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.knowman.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.knowman.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.knowman.io/privacy-policy
created: '2026-12-24'
description: 'KnowMan is an AI knowledge base for everything you save: links, articles and notes saved through its web app and Chrome extension become a searchable library that answers questions with citations and keeps your decisions and playbooks. Through the KnowMan MCP server, Claude Desktop, Claude Code, Codex, Cursor and other MCP-compatible agents can, with user-granted permissions, search the knowledge base, read saved items, decisions and playbooks, ask cited questions and save new links.'
image: https://www.knowman.io/og-image.png
json_schemas:
- name: ActionRecord
  property_count: 15
  slug: knowman-io-action-record
- name: AskMessage
  property_count: 11
  slug: knowman-io-ask-message
- name: ImpactDto
  property_count: 25
  slug: knowman-io-impact-dto
- name: IngestionRule
  property_count: 16
  slug: knowman-io-ingestion-rule
- name: MemoryProposal
  property_count: 15
  slug: knowman-io-memory-proposal
- name: Skill
  property_count: 16
  slug: knowman-io-skill
jsonld:
- class_count: 27
  name: Knowman Io Context
  property_count: 150
  slug: knowman-io-context
layout: provider
mcp_servers:
- description: Official KnowMan MCP server. Hosted Streamable HTTP endpoint at https://api.knowman.io/mcp (OAuth sign-in or Bearer API key) plus the open-source MIT local stdio package @knowman/mcp.
  name: KnowMan MCP Server
  slug: knowman-mcp-server
modified: '2026-12-24'
name: KnowMan
nav: Providers
network: true
overview: 'KnowMan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Ask API, Auth API, Feeds API, and 18 more. Tagged areas include Company, Knowledge Base, Artificial Intelligence, Bookmarks, and Read Later.


  The KnowMan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KnowMan''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: KnowMan Plans Pricing
  plan_count: 2
  slug: knowman-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 10
  name: KnowMan Rate Limits
  slug: knowman-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: KnowMan API Rules
  rule_count: 56
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 16
  slug: knowman-io-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: KnowMan Authentication
  slug: knowman-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: KnowMan Domain Security
  slug: knowman-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: KnowMan Trust Center
  slug: knowman-io-trust-center
  summary_line: SOC 2, ISO 27001
slug: knowman-io
tags:
- Company
- Knowledge Base
- Artificial Intelligence
- Bookmarks
- Read Later
- MCP
- AI Agents
- Productivity
website: https://www.knowman.io/
---
