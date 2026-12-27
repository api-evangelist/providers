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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.dimensionlabs.io
  baseurl_source: declared
  description: Read API for enriched conversational data. GET /export returns a zipFile handle for all dimension data across a set of bot IDs over a date range, optionally filtered to named prompts; GET /index is th
  name: Dashbot Export API
  phrasing_intents:
  - id: get_export
    intent: Export bot conversation data
    question: How do I export conversation data for my bots over a date range?
  phrasing_ops: 1
  slug: dashbot-export-api
- description: Write/ingest API for unstructured customer conversations. POST one message object per call to /track (realtime, timestamp within 24 hours) or /trackhistorical (older data), with platform, version, dir
  name: Dashbot Universal Tracker API
  slug: dashbot-universal-tracker-api
- description: Model Context Protocol endpoint served from the Dimension Labs documentation host. Answers JSON-RPC 2.0; tools/list is authorization-gated for anonymous clients, so the tool set is not publicly enumer
  name: Dimension Labs Documentation MCP
  slug: dashbot-mcp
- baseURL: https://api.dimensionlabs.io
  baseurl_source: declared
  description: The Index API from Dashbot — 1 operation(s) for index.
  name: Dashbot Index API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Get the index endpoint
    question: What is the first endpoint I need to document?
  phrasing_ops: 1
  slug: dashbot-index-api
artifact_total: 16
collections:
- collection_type: open
  name: Export API
  slug: open-dashbot-export-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.dimensionlabs.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dimensionlabs.io/docs/dimension-product-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dimensionlabs.io/docs/dimension-product-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dimensionlabs.io/reference/using-the-integration-guides
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dimensionlabs.io/reference/generating-dashbot-api-key
- group: auth
  href: https://artifacts.apis.io/dashbot/authentication/dashbot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dashbot-authentication.yml
- group: agent
  href: https://artifacts.apis.io/dashbot/llms/dashbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dashbot-llms.txt
- group: build
  href: https://artifacts.apis.io/dashbot/packages/dashbot-packages.yml
  title: ''
  type: Packages
  url: packages/dashbot-packages.yml
- group: build
  href: https://artifacts.apis.io/dashbot/packages/dashbot-packages.yml
  title: ''
  type: SDKs
  url: packages/dashbot-packages.yml
- group: design
  href: https://artifacts.apis.io/dashbot/errors/dashbot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dashbot-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/dashbot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/dashbot/security/dashbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashbot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dashbot/mcp/dashbot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dashbot-mcp.yml
- group: build
  href: https://artifacts.apis.io/dashbot/mcp/dashbot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dashbot-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/dashbot/conventions/dashbot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dashbot-conventions.yml
- group: design
  href: https://artifacts.apis.io/dashbot/data-model/dashbot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dashbot-data-model.yml
- group: design
  href: https://artifacts.apis.io/dashbot/lifecycle/dashbot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dashbot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dashbot/conformance/dashbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dashbot-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dimensionlabs.io/pricing
- group: commercial
  href: https://artifacts.apis.io/dashbot/plans/dashbot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dashbot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dashbot/rate-limits/dashbot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dashbot-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/dashbot/overlays/dashbot-export-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dashbot-export-api-overlay.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/actionably
- group: company
  title: ''
  type: Blog
  url: https://www.dimensionlabs.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dimensionlabs.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dimensionlabs.io/terms-of-service-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dimensionlabs.io/privacy-policy-policy
- group: start
  title: ''
  type: SignUp
  url: https://tally.so/r/pb5Zjb
- group: start
  title: ''
  type: Login
  url: https://next.dimensionlabs.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.dimensionlabs.io/docs/troubleshoting
- group: other
  href: https://artifacts.apis.io/dashbot/privacy/dashbot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dashbot-privacy-policy.yml
created: '2026-07-17'
description: Dashbot is a conversational-data analytics platform (now operating as Dimension Labs) that ingests chatbot, voice-assistant, live-chat, call, survey and other unstructured customer conversations and enriches them into structured "dimensions" for causal intelligence and reporting. Data is sent in through a Universal REST tracker and dozens of one-click integrations (Twilio, Slack, Intercom, Zendesk, Salesforce, Amazon Lex/Connect, Google Dialogflow, Genesys, Cognigy, Kore.ai, Rasa, and more), then explored through dashboards, data explorer, flows and an analytics Agent. A REST Export API (api.dimensionlabs.io) and first-party JavaScript, Python and Ruby SDKs let teams pull enriched data back out programmatically. Dashbot was surfaced as a portfolio company of bessemer-venture-partners; the company rebranded to Dimension Labs while the API and SDKs retain the Dashbot name (api.dashbot.io still responds).
finops:
- has_sources: true
  method: derived
  name: Dashbot Finops
  primary_unit: records
  service_category: ''
  slug: dashbot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dashbot.png
layout: provider
mcp_servers:
- description: Dimension Labs serves a Model Context Protocol endpoint from its own documentation host, https://docs.dimensionlabs.io/mcp. It is the MCP server that ships with their ReadMe documentation hub (the res
  name: Dashbot MCP Server
  slug: dimension-labs-docs
modified: '2026-08-14'
name: Dashbot
nav: Providers
network: true
overview: 'Dashbot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Export API, Index API, and 2 more. Tagged areas include Company, Artificial Intelligence, Conversational Analytics, Chatbots, and Voice Assistant.


  The Dashbot catalog on APIs.io includes 1 Spectral governance ruleset.


  Dashbot''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Dashbot Plans Pricing
  plan_count: 6
  slug: dashbot-plans-pricing
- name: Dashbot Price Estimates
  plan_count: 0
  slug: dashbot-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Dashbot Rate Limits
  slug: dashbot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Dashbot API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: dashbot-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 17.9
      score: 21.7
      weight: 0.15
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 45.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 52.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dashbot/dashbot-2026-07-25T211226.png
security:
- kind: authentication
  name: Dashbot Authentication
  slug: dashbot-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Dashbot Domain Security
  slug: dashbot-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Discover the Dimension Labs Export API surface
  slug: dashbot-discover-export-endpoints
  url: https://artifacts.apis.io/dashbot/skills/dashbot-discover-export-endpoints.md
- name: Export Dimension Labs enrichment data
  slug: dashbot-export-enrichment-data
  url: https://artifacts.apis.io/dashbot/skills/dashbot-export-enrichment-data.md
- name: Ingest conversation data into Dimension Labs
  slug: dashbot-ingest-conversation-data
  url: https://artifacts.apis.io/dashbot/skills/dashbot-ingest-conversation-data.md
slug: dashbot
tags:
- Company
- Artificial Intelligence
- Conversational Analytics
- Chatbots
- Voice Assistant
- Customer Experience
- Data Enrichment
- Analytics
- Contact Center
website: https://www.dimensionlabs.io/
---
