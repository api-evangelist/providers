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
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-12-12'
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
  slug: tinyfish-automation-api
- baseURL: https://agent.tinyfish.ai
  baseurl_source: declared
  description: Endpoints for retrieving automation run data
  name: TinyFish Runs API
  slug: tinyfish-runs-api
- baseURL: https://api.browser.tinyfish.ai
  baseurl_source: contract
  description: The TinyFish Browser API API from TinyFish — 1 operation(s) for tinyfish browser api.
  name: TinyFish Browser API
  slug: tinyfish-tinyfish-browser-api-api
- baseURL: https://api.search.tinyfish.ai
  baseurl_source: contract
  description: The TinyFish Search API API from TinyFish — 1 operation(s) for tinyfish search api.
  name: TinyFish Search API
  slug: tinyfish-tinyfish-search-api-api
- baseURL: https://api.browser.tinyfish.ai
  baseurl_source: contract
  description: The Usage API from TinyFish — 1 operation(s) for usage.
  name: TinyFish Usage API
  slug: tinyfish-usage-api
- baseURL: https://agent.tinyfish.ai
  baseurl_source: declared
  description: Vault credential management endpoints for connecting password managers and managing stored credentials
  name: TinyFish Vault API
  slug: tinyfish-vault-api
artifact_total: 23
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
  title: ''
  type: AgentSkills
  url: https://github.com/tinyfish-io/tinyfish-cookbook
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/tinyfish-io/tinyfish-web-agent-integrations
created: '2026-07-17'
description: 'TinyFish provides enterprise infrastructure for AI web agents — a unified platform that lets AI systems interact with the live web at scale. It ships four API surfaces: a Web Agent Automation API that turns natural-language goals into browser automations on real websites (sync, async, SSE-streaming, and batch), a Search API returning structured JSON from browser-rendered results, a Fetch API that converts rendered pages to clean markdown/JSON/HTML, and a Browser API for cloud CDP browser sessions with stealth/anti-bot capabilities. All APIs authenticate with an X-API-Key header, are documented at docs.tinyfish.ai with published OpenAPI specs and an llms.txt, and are exposed to assistants through an official hosted MCP server. TinyFish is the company behind the open-source AgentQL project and is backed by ICONIQ Capital.'
image: https://www.tinyfish.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at agent.tinyfish.ai over HTTP; 16 tools listed.
  name: TinyFish MCP Server
  slug: tinyfish
modified: '2026-10-06'
name: TinyFish
nav: Providers
network: true
overview: 'TinyFish publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Automation API, Runs API, Browser API, and 3 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Browser Automation, and Web Scraping.


  The TinyFish catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TinyFish''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, signup flow, pricing, and 32 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: TinyFish API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: tinyfish-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 59.4
    developer_ergonomics: 68.0
    discoverability: 80.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
skill_count: 4
skills:
- name: Automate logged-in sites with vault credentials
  slug: tinyfish-authenticated-automation-with-vault
- name: Run automations at scale (batch)
  slug: tinyfish-batch-automation
- name: Run a web automation goal
  slug: tinyfish-run-web-automation
- name: Search the web and fetch clean content
  slug: tinyfish-search-and-fetch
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
