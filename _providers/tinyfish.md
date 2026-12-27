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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: TinyFish Agentic Access
  operation_count: 17
  slug: tinyfish-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 4
apis:
- baseURL: https://agent.tinyfish.ai
  baseurl_source: declared
  description: Browser automation endpoints for executing tasks on websites
  name: TinyFish Automation API
  phrasing_intents:
  - id: runSse
    intent: Run an automation with real-time streaming
    question: How do I see browser progress and streaming video while an automation runs?
  - id: run
    intent: Run an automation and wait for the result
    question: How do I run an automation and wait for its final result in one response?
  - id: runAsync
    intent: Start an automation and get its run ID
    question: How do I kick off a long-running automation and get its run ID right away?
  - id: runBatch
    intent: Start many automations at once
    question: Can I start up to 100 automations in one request?
  phrasing_ops: 4
  slug: tinyfish-automation-api
- baseURL: https://agent.tinyfish.ai
  baseurl_source: declared
  description: Endpoints for retrieving automation run data
  name: TinyFish Runs API
  phrasing_intents:
  - id: listRuns
    intent: List automation runs
    question: Which browser automation runs have I started?
  - id: batchGetRuns
    intent: Get several runs by ID
    question: Can I fetch details for a batch of runs in one request?
  - id: batchCancelRuns
    intent: Cancel several runs in one request
    question: Can I cancel a batch of automation runs at once?
  - id: getRunById
    intent: Get an automation run
    question: What happened in one specific automation run?
  - id: cancelRunById
    intent: Cancel an automation run
    question: Can I stop a single automation run that's still running?
  phrasing_ops: 5
  slug: tinyfish-runs-api
- baseURL: https://api.browser.tinyfish.ai
  baseurl_source: contract
  description: The TinyFish Browser API API from TinyFish — 1 operation(s) for tinyfish browser api.
  name: TinyFish Browser API
  phrasing_intents:
  - id: createBrowserSession
    intent: Create a remote browser session
    question: How do I get a remote browser session I can control with CDP?
  phrasing_ops: 1
  slug: tinyfish-tinyfish-browser-api-api
- baseURL: https://api.search.tinyfish.ai
  baseurl_source: contract
  description: Search the web and get ranked web, news or research-paper results as JSON (title, snippet, URL), with filters for recency or date window, domain, country and language.
  name: TinyFish Search API
  phrasing_intents:
  - id: search
    intent: Search the web for structured results
    question: How do I get ranked web results with titles and snippets for a query?
  phrasing_ops: 1
  slug: tinyfish-tinyfish-search-api-api
- baseURL: https://api.browser.tinyfish.ai
  baseurl_source: contract
  description: The Usage API from TinyFish — 1 operation(s) for usage.
  name: TinyFish Usage API
  phrasing_intents:
  - id: listBrowserUsage
    intent: List browser session usage
    question: How much time did I spend in Tetra browser sessions?
  phrasing_ops: 1
  slug: tinyfish-usage-api
- baseURL: https://agent.tinyfish.ai
  baseurl_source: declared
  description: Vault credential management endpoints for connecting password managers and managing stored credentials
  name: TinyFish Vault API
  phrasing_intents:
  - id: connectVault
    intent: Connect a password manager vault
    question: How do I connect my 1Password vault to the agent?
  - id: listVaultConnections
    intent: List connected vault providers
    question: Which password managers are connected to my vault?
  - id: disconnectVault
    intent: Disconnect a vault provider
    question: How do I unlink a password manager from my vault?
  - id: listVaultItems
    intent: List available vault items
    question: What credentials are available from my connected vaults?
  - id: syncVaultItems
    intent: Sync vault items from connected providers
    question: How do I pull fresh credentials from my vaults?
  phrasing_ops: 5
  slug: tinyfish-vault-api
- baseURL: https://api.fetch.tinyfish.ai
  baseurl_source: declared
  description: TinyFetch fetches one or more URLs and returns clean page content as Markdown, HTML or a JSON document tree, for AI agents that need to read web pages.
  name: TinyFish Fetch API
  phrasing_intents:
  - id: fetchUrls
    intent: Fetch and extract content from URLs
    question: How do I get clean text from a JavaScript-heavy web page?
  - id: listFetchUsage
    intent: List fetch usage
    question: How many fetches has my account used?
  - id: listFetchRuns
    intent: List URL fetch runs
    question: Which URL fetches did we run in the last month?
  phrasing_ops: 3
  slug: tinyfish-fetch-api
artifact_total: 26
asyncapis:
- description: ''
  name: Tinyfish Agent Webhooks
  slug: tinyfish-agent-webhooks
collections:
- collection_type: open
  name: TinyFish Browser Automation API
  slug: open-tinyfish-automation-api
- collection_type: open
  name: TinyFish Browser Automation Runs API
  slug: open-tinyfish-runs-api
- collection_type: open
  name: TinyFish Browser Automation TinyFish Browser API API
  slug: open-tinyfish-tinyfish-browser-api-api
- collection_type: open
  name: TinyFish Browser Automation TinyFish Fetch API API
  slug: open-tinyfish-tinyfish-fetch-api-api
- collection_type: open
  name: TinyFish Browser Automation TinyFish Search API API
  slug: open-tinyfish-tinyfish-search-api-api
- collection_type: open
  name: TinyFish Browser Automation Usage API
  slug: open-tinyfish-usage-api
- collection_type: open
  name: TinyFish Browser Automation Vault API
  slug: open-tinyfish-vault-api
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tinyfish.ai/changelog
- group: design
  href: https://artifacts.apis.io/tinyfish/rules/tinyfish-rules.yml
  title: ''
  type: Spectral
  url: rules/tinyfish-rules.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/json-ld/tinyfish-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tinyfish-context.jsonld
- group: design
  href: https://artifacts.apis.io/tinyfish/vocabulary/tinyfish-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinyfish-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tinyfish.ai/security/vulnerability-disclosure-policy.txt
- group: design
  href: https://artifacts.apis.io/tinyfish/errors/tinyfish-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinyfish-problem-types.yml
- group: other
  href: https://artifacts.apis.io/tinyfish/a2a/tinyfish-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tinyfish-a2a.yml
- group: other
  href: https://artifacts.apis.io/tinyfish/hosts/tinyfish-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tinyfish-hosts.yml
- group: build
  href: https://artifacts.apis.io/tinyfish/integrations/tinyfish-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tinyfish-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tinyfish/vendors/tinyfish-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tinyfish-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tinyfish/security/tinyfish-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tinyfish-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tinyfish.ai/blog
- group: other
  href: https://artifacts.apis.io/tinyfish/overlays/tinyfish-browser-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tinyfish-browser-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tinyfish.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tinyfish.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tinyfish.ai/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tinyfish.ai/quick-start
- group: start
  title: ''
  type: Quickstart
  url: https://docs.tinyfish.ai/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://agent.tinyfish.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://pricing.tinyfish.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.tinyfish.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinyfish-io
- group: operate
  title: ''
  type: Support
  url: https://form.typeform.com/to/Ivk0DVRA
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tinyfish.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tinyfish.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://tinyfish.instatus.com
- group: agent
  href: https://artifacts.apis.io/tinyfish/mcp/tinyfish-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tinyfish-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tinyfish/llms/tinyfish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinyfish-llms.txt
- group: build
  href: https://artifacts.apis.io/tinyfish/packages/tinyfish-packages.yml
  title: ''
  type: Packages
  url: packages/tinyfish-packages.yml
- group: build
  href: https://artifacts.apis.io/tinyfish/packages/tinyfish-packages.yml
  title: ''
  type: SDKs
  url: packages/tinyfish-packages.yml
- group: build
  href: https://artifacts.apis.io/tinyfish/cli/tinyfish-cli.yml
  title: ''
  type: CLI
  url: cli/tinyfish-cli.yml
- group: auth
  href: https://artifacts.apis.io/tinyfish/authentication/tinyfish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinyfish-authentication.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/errors/tinyfish-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinyfish-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/conventions/tinyfish-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tinyfish-conventions.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/lifecycle/tinyfish-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tinyfish-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/conformance/tinyfish-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinyfish-conformance.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/data-model/tinyfish-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinyfish-data-model.yml
- group: design
  href: https://artifacts.apis.io/tinyfish/asyncapi/tinyfish-agent-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tinyfish-agent-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tinyfish/well-known/tinyfish-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tinyfish-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tinyfish/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tinyfish/agentic-access/tinyfish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tinyfish-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tinyfish/security/tinyfish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinyfish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tinyfish.ai/
- group: commercial
  href: https://artifacts.apis.io/tinyfish/terms/tinyfish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tinyfish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tinyfish/privacy/tinyfish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tinyfish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tinyfish/eligibility/tinyfish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tinyfish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tinyfish/ai-preferences/tinyfish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tinyfish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tinyfish/data-license/tinyfish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tinyfish-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tinyfish-io/tinyfish-cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tinyfish-io/tinyfish-web-agent-integrations
- group: other
  title: ''
  type: APICatalog
  url: https://www.tinyfish.ai/.well-known/api-catalog
created: '2026-07-17'
description: 'TinySearch is TinyFish''s web search API built for agents. It returns ranked web, news and research-paper results as structured JSON, and TinyFetch turns any URL into clean Markdown, HTML or a JSON document tree, on the same API key. TinyFish also provides enterprise infrastructure for AI web agents: the Web Agent (TinyAgent) Automation API turns natural-language goals into browser automations (sync, async, SSE-streaming and batch), and the Browser API provides cloud CDP browser sessions with stealth capabilities. The APIs are REST with an X-API-Key header, ship Python and TypeScript SDKs, publish OpenAPI contracts and an RFC 9727 API catalog, and are exposed to assistants through an official hosted MCP server. TinyFish is the company behind the open-source AgentQL project.'
image: https://www.tinyfish.ai/favicon.ico
jsonld:
- class_count: 1
  name: Tinyfish Context
  property_count: 8
  slug: tinyfish-context
layout: provider
mcp_servers:
- description: Remote MCP server at agent.tinyfish.ai over HTTP; 16 tools listed.
  name: TinyFish MCP Server
  slug: tinyfish
modified: '2026-10-06'
name: TinyFish
nav: Providers
network: true
overview: 'TinyFish publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Automation API, Runs API, Browser API, and 4 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Browser Automation, and Web Scraping.


  The TinyFish catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TinyFish''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, quickstart, signup flow, and 44 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: TinyFish API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 5
  slug: tinyfish-rules
score:
  band: strong
  composite: 56.5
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
    base: 54.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.48
  coverage:
    artifact_dirs: 39
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 68.0
    discoverability: 90.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tinyfish/tinyfish-2026-08-17T082359.png
security:
- kind: authentication
  name: TinyFish Authentication
  slug: tinyfish-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TinyFish Domain Security
  slug: tinyfish-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TinyFish Vulnerability Disclosure
  slug: tinyfish-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: automate-logged-in-sites-with-vault-credentials
  slug: tinyfish-authenticated-automation-with-vault
  url: https://artifacts.apis.io/tinyfish/skills/tinyfish-authenticated-automation-with-vault.md
- name: run-automations-at-scale-batch
  slug: tinyfish-batch-automation
  url: https://artifacts.apis.io/tinyfish/skills/tinyfish-batch-automation.md
- name: run-a-web-automation-goal
  slug: tinyfish-run-web-automation
  url: https://artifacts.apis.io/tinyfish/skills/tinyfish-run-web-automation.md
- name: search-the-web-and-fetch-clean-content
  slug: tinyfish-search-and-fetch
  url: https://artifacts.apis.io/tinyfish/skills/tinyfish-search-and-fetch.md
slug: tinyfish
tags:
- Company
- Artificial Intelligence
- AI Agents
- Browser Automation
- Web Scraping
- Search
- MCP
- Data Extraction
website: https://www.tinyfish.ai/
---
