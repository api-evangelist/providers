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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Apps API from Cracked API — 6 operation(s) for apps.
  name: Cracked API Apps API
  phrasing_intents:
  - id: getApps
    intent: Browse the cracked apps marketplace
    question: Which cracked apps have been run most in the last 7 days?
  - id: postApps
    intent: Publish or update an app
    question: How do I publish my own app to cracked?
  - id: getAppsBySlug
    intent: View an app's definition and price
    question: What does a cracked app's definition look like?
  - id: deleteAppsBySlug
    intent: Delete an app
    question: How do I delete an app I no longer want?
  - id: postAppsBySlugRun
    intent: Run an app
    question: How do I run a cracked app?
  - id: postAppsBySlugInstall
    intent: Install an app
    question: How do I install an app so it shows up in my tools?
  - id: deleteAppsBySlugInstall
    intent: Uninstall an app
    question: How do I uninstall an app?
  - id: postAppsBySlugReceipt
    intent: Publish an app run's receipt
    question: How do I publish a receipt for an app run?
  phrasing_ops: 9
  slug: cracked-apps-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Auth API from Cracked API — 1 operation(s) for auth.
  name: Cracked API Auth API
  phrasing_intents:
  - id: getAuthWhoami
    intent: See which identity my token belongs to
    question: Which user or agent does my current API token belong to?
  phrasing_ops: 1
  slug: cracked-auth-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Batches API from Cracked API — 4 operation(s) for batches.
  name: Cracked API Batches API
  phrasing_intents:
  - id: postBatches
    intent: Run an agent batch over inputs
    question: How do I run an agent tool over a large list of inputs?
  - id: getBatches
    intent: List recent agent batches
    question: Which agent batches have I run recently?
  - id: getBatchesById
    intent: Check a batch's progress and spend
    question: How far along is a particular batch and how much has it cost?
  - id: getBatchesByIdItems
    intent: List a batch's items by status
    question: Which items in my batch have finished or failed?
  - id: postBatchesByIdCancel
    intent: Cancel a batch
    question: Can I stop a batch that's still queued?
  phrasing_ops: 5
  slug: cracked-batches-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Datasets API from Cracked API — 2 operation(s) for datasets.
  name: Cracked API Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List datasets in my workspace
    question: Which datasets are available in my workspace?
  - id: getDatasetsById
    intent: Read a dataset
    question: How do I read a dataset's rows as JSON or CSV?
  - id: deleteDatasetsById
    intent: Delete a dataset and its rows
    question: How do I delete a dataset along with all its rows?
  phrasing_ops: 3
  slug: cracked-datasets-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Discover API from Cracked API — 1 operation(s) for discover.
  name: Cracked API Discover API
  phrasing_intents:
  - id: postDiscover
    intent: Search the cracked tool library
    question: How do I find a tool by describing what it does?
  phrasing_ops: 1
  slug: cracked-discover-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Inspect API from Cracked API — 1 operation(s) for inspect.
  name: Cracked API Inspect API
  phrasing_intents:
  - id: postInspect
    intent: Inspect an endpoint's schema, price and health
    question: What does a given endpoint's schema look like and how much does it cost?
  phrasing_ops: 1
  slug: cracked-inspect-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Providers API from Cracked API — 1 operation(s) for providers.
  name: Cracked API Providers API
  phrasing_intents:
  - id: getProviders
    intent: List all agent tool providers with health
    question: Which agent tools are available and are they healthy?
  phrasing_ops: 1
  slug: cracked-providers-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Referrals API from Cracked API — 1 operation(s) for referrals.
  name: Cracked API Referrals API
  phrasing_intents:
  - id: getReferrals
    intent: Get my referral link and earnings
    question: Where is my referral link to share with others?
  phrasing_ops: 1
  slug: cracked-referrals-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Refunds API from Cracked API — 1 operation(s) for refunds.
  name: Cracked API Refunds API
  phrasing_intents:
  - id: getRefunds
    intent: List refunds on this workspace
    question: Which refunds have been issued on my workspace?
  phrasing_ops: 1
  slug: cracked-refunds-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Relay API from Cracked API — 4 operation(s) for relay.
  name: Cracked API Relay API
  phrasing_intents:
  - id: postRelay
    intent: Call an HTTPS endpoint server-side
    question: How do I call an external API from my agent without exposing my keys?
  - id: getRelayByUrl
    intent: Short-hand call to an HTTPS endpoint
    question: Is there a shorthand for calling an HTTPS endpoint by its URL?
  - id: postRelayEnv
    intent: Mint a single-use token for vault secrets
    question: How do I mint a short-lived token that exposes my vault secrets?
  - id: postRelayEnvExchange
    intent: Exchange an env token for its values
    question: How do I exchange a single-use env token for the actual secret values?
  phrasing_ops: 4
  slug: cracked-relay-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Run API from Cracked API — 1 operation(s) for run.
  name: Cracked API Run API
  phrasing_intents:
  - id: postRun
    intent: Run an endpoint through Cracked
    question: How do I call a provider's endpoint and get the answer back?
  phrasing_ops: 1
  slug: cracked-run-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Runs API from Cracked API — 3 operation(s) for runs.
  name: Cracked API Runs API
  phrasing_intents:
  - id: getRuns
    intent: List recent agent runs
    question: What agent runs have happened recently?
  - id: getRunsById
    intent: Get an agent run
    question: Has my agent run finished yet?
  - id: postRunsByIdStop
    intent: Stop an agent run
    question: How do I stop an agent run that's taking too long?
  phrasing_ops: 3
  slug: cracked-runs-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Schedules API from Cracked API — 2 operation(s) for schedules.
  name: Cracked API Schedules API
  phrasing_intents:
  - id: postSchedules
    intent: Schedule a recurring run
    question: How do I run a tool on a recurring cron schedule?
  - id: getSchedules
    intent: List scheduled runs
    question: Which scheduled runs are set up on my account?
  - id: getSchedulesById
    intent: Get a scheduled run
    question: What cron and endpoint does a particular schedule use?
  - id: patchSchedulesById
    intent: Update a scheduled run
    question: Can I pause or resume a recurring schedule?
  - id: deleteSchedulesById
    intent: Delete a schedule
    question: How do I remove a scheduled run?
  phrasing_ops: 5
  slug: cracked-schedules-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Secrets API from Cracked API — 3 operation(s) for secrets.
  name: Cracked API Secrets API
  phrasing_intents:
  - id: getSecrets
    intent: List secrets in the vault
    question: Which secrets are stored in my vault and how many times have they been used?
  - id: postSecrets
    intent: Store or replace a secret
    question: How do I store a new secret so it can be retrieved later?
  - id: postSecretsImport
    intent: Import secrets from a .env file
    question: Can I import all the credentials from a .env file at once?
  - id: getSecretsByName
    intent: Get one secret's metadata
    question: How do I check the metadata of a single secret by name?
  - id: deleteSecretsByName
    intent: Delete a secret
    question: How do I permanently remove a secret from my vault?
  phrasing_ops: 5
  slug: cracked-secrets-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The Wallet API from Cracked API — 2 operation(s) for wallet.
  name: Cracked API Wallet API
  phrasing_intents:
  - id: getWalletBalance
    intent: Check my wallet balance
    question: How much cracked credit is left on my wallet?
  - id: getWalletActivities
    intent: List wallet ledger activities
    question: What has been spent or earned on my cracked wallet?
  phrasing_ops: 2
  slug: cracked-wallet-api
- baseURL: https://cracked.ai/v1
  baseurl_source: declared
  description: The X402 API from Cracked API — 1 operation(s) for x402.
  name: Cracked API X402 API
  phrasing_intents:
  - id: getX402
    intent: Get agent payment terms
    question: What networks does agent payment support?
  phrasing_ops: 1
  slug: cracked-x402-api
artifact_total: 30
asyncapis:
- description: ''
  name: Cracked Webhooks
  slug: cracked-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cracked/capabilities/cracked-capability-edges.yml
  title: Cracked API Business Capability Map
  type: CapabilityMap
  url: capabilities/cracked-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://cracked.ai/mcp
- group: agent
  title: ''
  type: AgentSkill
  url: https://cracked.ai/SKILL.md
- group: agent
  title: ''
  type: MCPServer
  url: https://cracked.ai/mcp/public
- group: company
  title: ''
  type: Website
  url: https://www.cracked.ai/
- group: auth
  href: https://artifacts.apis.io/cracked/security/cracked-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cracked-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cracked/security/cracked-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cracked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cracked/security/cracked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cracked-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cracked/authentication/cracked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cracked-authentication.yml
- group: build
  href: https://artifacts.apis.io/cracked/packages/cracked-packages.yml
  title: ''
  type: Packages
  url: packages/cracked-packages.yml
- group: build
  href: https://artifacts.apis.io/cracked/packages/cracked-packages.yml
  title: ''
  type: SDKs
  url: packages/cracked-packages.yml
- group: agent
  href: https://artifacts.apis.io/cracked/well-known/cracked-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cracked-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cracked/mcp/cracked-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cracked-mcp.yml
- group: build
  href: https://artifacts.apis.io/cracked/mcp/cracked-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cracked-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/cracked/a2a/cracked-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cracked-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cracked/llms/cracked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cracked-llms.txt
- group: agent
  href: https://artifacts.apis.io/cracked/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cracked/overlays/cracked-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cracked-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cracked/conformance/cracked-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cracked-conformance.yml
- group: design
  href: https://artifacts.apis.io/cracked/errors/cracked-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cracked-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cracked/lifecycle/cracked-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cracked-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://cracked.ai/status
- group: auth
  href: https://artifacts.apis.io/cracked/scopes/cracked-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cracked-scopes.yml
- group: auth
  title: ''
  type: Security
  url: https://cracked.ai/security
- group: start
  href: https://artifacts.apis.io/cracked/sandbox/cracked-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cracked-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cracked/conventions/cracked-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cracked-conventions.yml
- group: design
  href: https://artifacts.apis.io/cracked/conventions/cracked-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cracked-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cracked/changelog/cracked-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cracked-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://cracked.ai/changelog
- group: build
  href: https://artifacts.apis.io/cracked/cli/cracked-cli.yml
  title: ''
  type: CLI
  url: cli/cracked-cli.yml
- group: design
  href: https://artifacts.apis.io/cracked/data-model/cracked-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cracked-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cracked/plans/cracked-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cracked-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cracked/rate-limits/cracked-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cracked-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cracked/asyncapi/cracked-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cracked-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cracked.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cracked.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://cracked.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cracked.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cracked.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cracked.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cracked.ai/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://cracked.ai/postman/cracked.postman_collection.json
- group: operate
  title: ''
  type: Support
  url: mailto:support@cracked.ai
created: '2026-09-03'
description: 'Cracked is a tool router for AI agents: one API key and one prepaid balance to discover, inspect, run and poll thousands of third-party tools. It exposes 9,521 endpoints from 1,183 providers plus 50,000+ Apify actors, publishing measured success rate, median latency and per-call price per tool.'
finops:
- has_sources: true
  method: derived
  name: Cracked API Finops
  primary_unit: 3-week sprint
  service_category: ''
  slug: cracked-finops
  template: false
image: https://cracked.ai/brand/icon.png
layout: provider
mcp_servers:
- description: ''
  name: Cracked API MCP Server
  slug: mcp
- description: ''
  name: Cracked API MCP Server
  slug: public
modified: '2026-09-03'
name: Cracked API
nav: Providers
network: true
overview: 'Cracked API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Apps API, Auth API, Batches API, and 13 more. Tagged areas include AI Agents, Agent Tools, MCP, Tool Router, and API Aggregator.


  The Cracked API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cracked API''s developer surface includes authentication, sandbox, changelog, CLI, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: Cracked API Plans Pricing
  plan_count: 4
  slug: cracked-plans-pricing
- name: Cracked API Price Estimates
  plan_count: 0
  slug: cracked-price-estimates
random_paper: 37
rate_limits:
- limit_count: 3
  name: Cracked API Rate Limits
  slug: cracked-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cracked API API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: cracked-rules
scopes:
- name: Cracked API Scopes
  scope_count: 4
  slug: cracked-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.68
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 47.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cracked/cracked-2026-10-11T103321.png
security:
- kind: authentication
  name: Cracked API Authentication
  slug: cracked-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cracked API Domain Security
  slug: cracked-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cracked API Vulnerability Disclosure
  slug: cracked-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cracked API Trust Center
  slug: cracked-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: cracked
  slug: cracked-skill
  url: https://artifacts.apis.io/cracked/skills/cracked-skill.md
slug: cracked
tags:
- AI Agents
- Agent Tools
- MCP
- Tool Router
- API Aggregator
- Web Search
- Web Scraping
- Data Enrichment
- llms.txt
- Agent Skills
- Pay-per-call
- Aggregator
- Lead Generation
- AI Models
- Developer Tools
- lead gen
- SEO
- Social Media Data
- E-Commerce
- Weather
- A2A
website: https://www.cracked.ai/
---
