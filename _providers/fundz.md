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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Company profiles, funding rounds, SEC filings and fund formations, keyed to real-time business events.
  name: Fundz API
  slug: fundz-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Company acquisitions and M&A events, with acquirer and target organization records where disclosed.
  name: Fundz Acquisitions API
  phrasing_intents:
  - id: listAcquisitions
    intent: Monitor mergers and acquisitions
    question: Which companies were acquired in a given industry last quarter?
  phrasing_ops: 1
  slug: fundz-acquisitions-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Business agreements and partnerships announced by companies — distribution, licensing, joint ventures and similar.
  name: Fundz Agreements API
  phrasing_intents:
  - id: listAgreements
    intent: List business agreements between companies
    question: What partnerships or distribution agreements have companies announced?
  phrasing_ops: 1
  slug: fundz-agreements-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Regulation CF and Regulation A crowdfunding campaigns, sourced from SEC Form C and Form 1-A filings.
  name: Fundz Crowdfundings API
  phrasing_intents:
  - id: listCrowdfundings
    intent: List crowdfunding campaigns
    question: Which crowdfunding campaigns are live or completed?
  phrasing_ops: 1
  slug: fundz-crowdfundings-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Executive hires and appointments — new C-level, VP and board appointments at private and public companies.
  name: Fundz Executives API
  phrasing_intents:
  - id: listExecutiveAppointments
    intent: Track C-level executive appointments
    question: Who has been hired as a C-level executive at a company recently?
  phrasing_ops: 1
  slug: fundz-executives-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Funding rounds — seed through late-stage venture and private equity — with the investors on the round and the full organization record.
  name: Fundz Fundings API
  phrasing_intents:
  - id: listFundings
    intent: List funding rounds
    question: Which companies raised venture capital in the last quarter?
  phrasing_ops: 1
  slug: fundz-fundings-api
- baseURL: https://api.fundz.net
  baseurl_source: declared
  description: Product launches and major product announcements.
  name: Fundz Products API
  phrasing_intents:
  - id: listProductLaunches
    intent: List product launches and feature releases
    question: Which companies launched new products last quarter?
  phrasing_ops: 1
  slug: fundz-products-api
- description: 'The agent-facing Fundz surface, served on the same host under /v1/watch/*: AI-scored leads matched to an ICP, a raw business-event feed, a company watchlist, nightly market aggregates, and signed webh'
  name: FundzWatch API
  slug: fundzwatch-api
artifact_total: 27
asyncapis:
- description: ''
  name: Fundz Webhooks
  slug: fundz-webhooks
collections:
- collection_type: open
  name: Fundz Acquisitions API
  slug: open-fundz-acquisitions-api
- collection_type: open
  name: Fundz Agreements API
  slug: open-fundz-agreements-api
- collection_type: open
  name: Fundz Crowdfundings API
  slug: open-fundz-crowdfundings-api
- collection_type: open
  name: Fundz Executives API
  slug: open-fundz-executives-api
- collection_type: open
  name: Fundz Fundings API
  slug: open-fundz-fundings-api
- collection_type: open
  name: Fundz Products API
  slug: open-fundz-products-api
common:
- group: agent
  href: https://artifacts.apis.io/fundz/mcp/fundz-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/fundz-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/fundz/capabilities/fundz-capability-edges.yml
  title: Fundz Business Capability Map
  type: CapabilityMap
  url: capabilities/fundz-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/fundz/security/fundz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundz.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundz.net/fundz-api
- group: commercial
  title: ''
  type: Pricing
  url: https://fundz.net/pricing
- group: start
  title: ''
  type: Signup
  url: https://fundz.net/api-trial
- group: agent
  title: ''
  type: LlmsText
  url: https://app.fundz.net/llms.txt
- group: agent
  href: https://artifacts.apis.io/fundz/mcp/fundz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundz-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/fundz/plans/fundz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundz-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/fundz/authentication/fundz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundz-authentication.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Fund-z/fundzwatch-mcp
- group: build
  href: https://artifacts.apis.io/fundz/packages/fundz-packages.yml
  title: ''
  type: Packages
  url: packages/fundz-packages.yml
- group: build
  href: https://artifacts.apis.io/fundz/packages/fundz-packages.yml
  title: ''
  type: SDKs
  url: packages/fundz-packages.yml
- group: build
  href: https://artifacts.apis.io/fundz/mcp/fundz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fundz-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/fundz/conventions/fundz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fundz-conventions.yml
- group: design
  href: https://artifacts.apis.io/fundz/errors/fundz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundz-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/fundz/rate-limits/fundz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fundz/lifecycle/fundz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundz/conformance/fundz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundz-conformance.yml
- group: design
  href: https://artifacts.apis.io/fundz/data-model/fundz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundz-data-model.yml
- group: start
  href: https://artifacts.apis.io/fundz/sandbox/fundz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fundz-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fundz/asyncapi/fundz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fundz-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fundz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fundz/llms/fundz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundz-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://app.fundz.net/knowledge/api-references
- group: start
  title: ''
  type: GettingStarted
  url: https://app.fundz.net/knowledge/api-references/authentication
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fundz.net/fundz-api
- group: other
  title: ''
  type: KnowledgeBase
  url: https://app.fundz.net/knowledge
- group: operate
  title: ''
  type: Support
  url: https://www.fundz.net/contact
- group: company
  title: ''
  type: Blog
  url: https://www.fundz.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fund-z
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Fund-z/fundz-api-spec
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundz.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundz.net/privacy
- group: other
  title: ''
  type: Licensing
  url: https://www.fundz.net/fundz-data-licensing
- group: commercial
  href: https://artifacts.apis.io/fundz/terms/fundz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fundz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fundz/privacy/fundz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fundz/eligibility/fundz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fundz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fundz/ai-preferences/fundz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fundz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fundz/data-license/fundz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fundz-data-license.yml
created: '2026-08-03'
description: 'Fundz is an event-first business intelligence platform, founded 2015, tracking 200,000+ companies and surfacing funding rounds, executive changes, M&A activity, SEC filings (8-K, 10-K, 10-Q, Form D) and website modifications in real time. Rather than storing millions of static records it focuses on companies showing active signals, and scores them against each user''s criteria. The API exposes company profiles, fundings, SEC filings and fund formations from api.fundz.net with an API key in the Authorization header. It sits in the same category as Harmonic and Crunchbase, and competes explicitly on access: an API key is free and issued instantly with no card and no sales call, and pricing is published rather than quoted. Fundz also ships an MCP server listed on the official Model Context Protocol registry, and publishes an llms.txt.'
finops:
- has_sources: true
  method: derived
  name: Fundz Finops
  primary_unit: ''
  service_category: ''
  slug: fundz-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundz.png
layout: provider
mcp_servers:
- description: 'FundzWatch MCP server, listed on the OFFICIAL Model Context Protocol registry — not only a third-party directory. It is distributed as an npm package over stdio: an agent operator installs and runs it'
  name: io.github.Fund-z/fundzwatch
  slug: io-github-fund-z-fundzwatch
modified: '2026-08-14'
name: Fundz
nav: Providers
network: true
overview: 'Fundz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Acquisitions API, Agreements API, Crowdfundings API, and 5 more. Tagged areas include Business Intelligence, Funding, Private Markets, Mergers and Acquisitions, and SEC Filings.


  The Fundz catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fundz''s developer surface includes documentation, pricing, signup flow, authentication, sandbox, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Fundz Plans Pricing
  plan_count: 12
  slug: fundz-plans-pricing
- name: Fundz Plans
  plan_count: 0
  slug: fundz-plans
- name: Fundz Price Estimates
  plan_count: 0
  slug: fundz-price-estimates
random_paper: 31
rate_limits:
- limit_count: 5
  name: Fundz Rate Limits
  slug: fundz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: Fundz API Rules
  rule_count: 80
  severity_counts:
    error: 76
    hint: 0
    info: 2
    warn: 2
  slug: fundz-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.88
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 67.8
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 61.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fundz/fundz-2026-08-17T123449.png
security:
- kind: authentication
  name: Fundz Authentication
  slug: fundz-authentication
  summary_line: apiKey/http-bearer · 4 schemes
- kind: domain-security
  name: Fundz Domain Security
  slug: fundz-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Reach Fundz data from an agent without a paid API key
  slug: fundz-agent-access-via-mcp
  url: https://artifacts.apis.io/fundz/skills/fundz-agent-access-via-mcp.md
- name: Sweep every Fundz signal type for a target account list
  slug: fundz-sweep-account-signals
  url: https://artifacts.apis.io/fundz/skills/fundz-sweep-account-signals.md
- name: Track new funding rounds with Fundz
  slug: fundz-track-funding-rounds
  url: https://artifacts.apis.io/fundz/skills/fundz-track-funding-rounds.md
slug: fundz
tags:
- Business Intelligence
- Funding
- Private Markets
- Mergers and Acquisitions
- SEC Filings
- Signals
- Sales Intelligence
- MCP
- Agents
website: https://www.fundz.net/
---
