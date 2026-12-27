---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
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
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ExtractHub Agentic Access
  operation_count: 9
  slug: extracthub-io-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets AI agents such as Claude Code, Claude Desktop and Cursor search extractors, extract pages, run jobs, batches and pipelines, and author and release extract
  name: ExtractHub MCP Server
  slug: mcp-server
- baseURL: https://api.extracthub.io
  baseurl_source: declared
  description: 'Extract many URLs in the background: submit, poll, read results, cancel'
  name: ExtractHub Batch API
  slug: extracthub-io-batch-api
- baseURL: https://api.extracthub.io
  baseurl_source: declared
  description: The Extractor API from ExtractHub, for extractor.
  name: ExtractHub Extractor API
  slug: extracthub-io-extractor-api
- baseURL: https://api.extracthub.io
  baseurl_source: declared
  description: 'Realtime Extract requests that became async jobs (202): status, result and cancel'
  name: ExtractHub Jobs API
  slug: extracthub-io-jobs-api
artifact_total: 14
asyncapis:
- description: ''
  name: Extracthub Io Webhooks
  slug: extracthub-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/extracthub-io/asyncapi/extracthub-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/extracthub-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/extracthub-io/agentic-access/extracthub-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extracthub-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/extracthub-io/rate-limits/extracthub-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/extracthub-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/extracthub-io/plans/extracthub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extracthub-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/rules/extracthub-io-rules.yml
  title: ''
  type: Spectral
  url: rules/extracthub-io-rules.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/vocabulary/extracthub-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extracthub-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/extracthub-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/conventions/extracthub-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/extracthub-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/conventions/extracthub-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/extracthub-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/extracthub-io/sandbox/extracthub-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/extracthub-io-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://extracthub.io/blog/versioned-web-scraper
- group: design
  href: https://artifacts.apis.io/extracthub-io/lifecycle/extracthub-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/extracthub-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/errors/extracthub-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/extracthub-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/errors/extracthub-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extracthub-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extracthub-io/conformance/extracthub-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extracthub-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extracthub-io/llms/extracthub-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extracthub-io-llms.txt
- group: build
  href: https://artifacts.apis.io/extracthub-io/mcp/extracthub-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/extracthub-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/extracthub-io/mcp/extracthub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/extracthub-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/extracthub-io/hosts/extracthub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/extracthub-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/extracthub-io/integrations/extracthub-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/extracthub-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/extracthub-io/vendors/extracthub-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/extracthub-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/extracthub-io/packages/extracthub-io-packages.yml
  title: ''
  type: SDKs
  url: packages/extracthub-io-packages.yml
- group: build
  href: https://artifacts.apis.io/extracthub-io/packages/extracthub-io-packages.yml
  title: ''
  type: Packages
  url: packages/extracthub-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/extracthub-io/authentication/extracthub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extracthub-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/extracthub-io/security/extracthub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extracthub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extracthub.io/
- group: docs
  title: ''
  type: APIReference
  url: https://extracthub.io/api-reference
- group: docs
  title: ''
  type: Documentation
  url: https://extracthub.io/api-reference
- group: company
  title: ''
  type: Blog
  url: https://extracthub.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extracthub.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extracthub.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/extracthub-io
- group: start
  title: ''
  type: SignUp
  url: https://dash.extracthub.io
- group: commercial
  title: ''
  type: Pricing
  url: https://extracthub.io/#pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://extracthub.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://extracthub.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://extracthub.io/privacy
created: '2026-12-25'
description: ExtractHub is a web scraping API and web data extraction platform operated by PT Pawang Komputasi Nusantara (Yogyakarta, Indonesia). An extractor is a saved, semantically versioned web scraper for one kind of page, built by a coding agent with the ExtractHub skill or MCP server or in ExtractHub Studio; callers pin a released version and run it through a realtime REST endpoint, async jobs, the Batch API, pipelines or a remote MCP server, paying per successful extraction from prepaid USD credit.
image: https://extracthub.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.extracthub.io over streamable HTTP requiring an API key; 25 tools listed.
  name: ExtractHub MCP server
  slug: extracthub-mcp-server
modified: '2026-12-25'
name: ExtractHub
nav: Providers
network: true
overview: 'ExtractHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Batch API, Extractor API, Jobs API, and 1 more. Tagged areas include Company, Web Scraping, Data Extraction, MCP, and AI Agents.


  The ExtractHub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ExtractHub''s developer surface includes sandbox, authentication, API reference, documentation, engineering blog, signup flow, pricing, and 30 more developer resources.'
plans:
- name: ExtractHub Plans Pricing
  plan_count: 4
  slug: extracthub-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: ExtractHub Rate Limits
  slug: extracthub-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ExtractHub API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: extracthub-io-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ExtractHub Authentication
  slug: extracthub-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ExtractHub Domain Security
  slug: extracthub-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: extract-a-page
  slug: extracthub-io-extract-a-page
  url: https://artifacts.apis.io/extracthub-io/skills/extracthub-io-extract-a-page.md
- name: run-a-batch
  slug: extracthub-io-run-a-batch
  url: https://artifacts.apis.io/extracthub-io/skills/extracthub-io-run-a-batch.md
slug: extracthub-io
tags:
- Company
- Web Scraping
- Data Extraction
- MCP
- AI Agents
- Structured Data
- Batch Processing
website: https://extracthub.io/
---
