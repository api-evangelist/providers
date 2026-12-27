---
access_model:
  confidence: high
  label: Self-serve signup with a 30-day trial
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - https://knownwell.com/pricing/
  - https://knownwell.com/free-trial/
  - https://api.knownwell.com/ci/docs
  - authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Knownwell Agentic Access
  operation_count: 27
  slug: knownwell-agentic-access
  summary_line: 27 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The alignment API from Knownwell — 2 operation(s) for alignment. Returns the Red/Amber/Green alignment read a client team files by hand each week, alongside the machine-computed Knownwell score, so th
  name: Knownwell Alignment API
  phrasing_intents:
  - id: list_client_alignments_v1_clients_alignment_get
    intent: List every client's alignment
    question: What is the Red/Amber/Green alignment of each client?
  - id: get_client_alignment_v1_clients__client_id__alignment_get
    intent: Get one client's alignment
    question: What is the alignment read for a specific client?
  phrasing_ops: 2
  slug: knownwell-alignment-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The api-keys API from Knownwell — 2 operation(s) for api-keys.
  name: Knownwell API Keys API
  phrasing_intents:
  - id: create_api_key_v1_api_keys_post
    intent: Create an API key
    question: How do I generate a new API key for a customer?
  - id: list_api_keys_v1_api_keys_get
    intent: List my API keys
    question: Which API keys have I created?
  - id: revoke_api_key_v1_api_keys__key_id__delete
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  phrasing_ops: 3
  slug: knownwell-api-keys-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The clients API from Knownwell — 14 operation(s) for clients.
  name: Knownwell Clients API
  phrasing_intents:
  - id: list_clients_v1_clients_get
    intent: List clients
    question: Which clients are in my portfolio?
  - id: get_portfolio_health_v1_clients_portfolio_health_get
    intent: Get portfolio health
    question: How healthy is my client portfolio overall?
  - id: get_trending_clients_v1_clients_trending_get
    intent: List trending clients
    question: Which of my clients are trending up in Knownwell scores?
  - id: search_clients_v1_clients_search_get
    intent: Search clients
    question: How do I find a client by name?
  - id: get_statistics_v1_clients_statistics_overview_get
    intent: Get client statistics overview
    question: What are the overall statistics for my clients?
  - id: export_clients_csv_v1_clients_export_csv_get
    intent: Export clients as CSV
    question: How do I download all my clients as a CSV?
  - id: get_clients_by_risk_v1_clients_by_risk__risk_level__get
    intent: List clients at a risk level
    question: How many of my clients are rated at a high risk?
  - id: get_client_v1_clients__client_id__get
    intent: Get a client
    question: How do I look up one client's details?
  phrasing_ops: 14
  slug: knownwell-clients-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The documentation API from Knownwell — 1 operation(s) for documentation.
  name: Knownwell Documentation API
  phrasing_intents:
  - id: documentation_docs_get
    intent: Serve custom API documentation
    question: Where is the custom API documentation served from?
  phrasing_ops: 1
  slug: knownwell-documentation-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The health API from Knownwell — 1 operation(s) for health.
  name: Knownwell Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the Knownwell service health
    question: Is the Knownwell service up and responding?
  phrasing_ops: 1
  slug: knownwell-health-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The portfolios API from Knownwell — 2 operation(s) for portfolios.
  name: Knownwell Portfolios API
  phrasing_intents:
  - id: list_portfolios_v1_portfolios_get
    intent: List portfolios
    question: Which portfolios exist in Knownwell?
  - id: get_portfolio_v1_portfolios__portfolio_id__get
    intent: Get a portfolio
    question: How do I look up one portfolio by ID?
  phrasing_ops: 2
  slug: knownwell-portfolios-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The root API from Knownwell — 1 operation(s) for root.
  name: Knownwell Root API
  phrasing_intents:
  - id: root__get
    intent: Get the root endpoint
    question: Where do I start to read Knownwell's API documentation?
  phrasing_ops: 1
  slug: knownwell-root-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The status API from Knownwell — 1 operation(s) for status.
  name: Knownwell Status API
  phrasing_intents:
  - id: status_page_status_get
    intent: Open the Knownwell status page
    question: Where is the Knownwell status page?
  phrasing_ops: 1
  slug: knownwell-status-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The streams API from Knownwell — 1 operation(s) for streams.
  name: Knownwell Streams API
  phrasing_intents:
  - id: list_all_streams_v1_streams_get
    intent: List streams
    question: Which streams are available in Knownwell?
  phrasing_ops: 1
  slug: knownwell-streams-api
- baseURL: https://api.knownwell.com/ci/v1
  baseurl_source: declared
  description: The topics API from Knownwell — 1 operation(s) for topics.
  name: Knownwell Topics API
  phrasing_intents:
  - id: list_topics_v1_topics_get
    intent: List topics
    question: What topics are available in Knownwell?
  phrasing_ops: 1
  slug: knownwell-topics-api
artifact_total: 32
collections:
- collection_type: open
  name: Knownwell api-keys API
  slug: open-knownwell-api-keys-api
- collection_type: open
  name: Knownwell api-keys clients API
  slug: open-knownwell-clients-api
- collection_type: open
  name: Knownwell api-keys documentation API
  slug: open-knownwell-documentation-api
- collection_type: open
  name: Knownwell api-keys health API
  slug: open-knownwell-health-api
- collection_type: open
  name: Knownwell api-keys portfolios API
  slug: open-knownwell-portfolios-api
- collection_type: open
  name: Knownwell api-keys root API
  slug: open-knownwell-root-api
- collection_type: open
  name: Knownwell api-keys status API
  slug: open-knownwell-status-api
- collection_type: open
  name: Knownwell api-keys streams API
  slug: open-knownwell-streams-api
- collection_type: open
  name: Knownwell api-keys topics API
  slug: open-knownwell-topics-api
common:
- group: other
  href: https://artifacts.apis.io/knownwell/capabilities/knownwell-capability-edges.yml
  title: Knownwell Business Capability Map
  type: CapabilityMap
  url: capabilities/knownwell-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://knownwell.com/feed/
- group: other
  href: https://artifacts.apis.io/knownwell/overlays/knownwell-ci-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/knownwell-ci-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/knownwell/agentic-access/knownwell-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knownwell-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/knownwell/security/knownwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knownwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knownwell.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.knownwell.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.knownwell.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.knownwell.com/docs#introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://api.knownwell.com/docs#get-started
- group: build
  title: ''
  type: Postman
  url: https://api.knownwell.com/static/knownwell-api-postman-collection.json
- group: company
  title: ''
  type: Blog
  url: https://knownwell.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://knownwell.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://knownwell.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://knownwell.com/experience-the-knownwell-platform-checkout/
- group: start
  title: ''
  type: Login
  url: https://ci.knownwell.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knownwell.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knownwell.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.knownwell.com
- group: auth
  href: https://artifacts.apis.io/knownwell/security/knownwell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/knownwell-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://knownwell.com/security/
- group: auth
  title: ''
  type: Security
  url: https://knownwell.com/security/
- group: auth
  href: https://artifacts.apis.io/knownwell/security/knownwell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knownwell-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/knownwell/llms/knownwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knownwell-llms.txt
- group: auth
  href: https://artifacts.apis.io/knownwell/authentication/knownwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knownwell-authentication.yml
- group: design
  href: https://artifacts.apis.io/knownwell/conventions/knownwell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knownwell-conventions.yml
- group: operate
  href: https://artifacts.apis.io/knownwell/rate-limits/knownwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knownwell-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/knownwell/errors/knownwell-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knownwell-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knownwell/lifecycle/knownwell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knownwell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/knownwell/conformance/knownwell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knownwell-conformance.yml
- group: design
  href: https://artifacts.apis.io/knownwell/data-model/knownwell-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knownwell-data-model.yml
- group: build
  href: https://artifacts.apis.io/knownwell/examples/knownwell-code-examples.yml
  title: ''
  type: Examples
  url: examples/knownwell-code-examples.yml
- group: agent
  href: https://artifacts.apis.io/knownwell/mcp/knownwell-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/knownwell-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knownwell/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/knownwell/plans/knownwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knownwell-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/knownwell/sandbox/knownwell-sandbox.yml
  title: ''
  type: Console
  url: sandbox/knownwell-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/knownwell/terms/knownwell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/knownwell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/knownwell/privacy/knownwell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knownwell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/knownwell/compliance/knownwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/knownwell-compliance.yml
- group: other
  href: https://artifacts.apis.io/knownwell/eligibility/knownwell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/knownwell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/knownwell/ai-preferences/knownwell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/knownwell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/knownwell/data-license/knownwell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/knownwell-data-license.yml
created: '2026-07-17'
description: Knownwell is an AI-powered commercial intelligence platform for B2B professional services firms, built around client retention and expansion rather than new-logo acquisition. The platform ingests communications, CRM records, and enterprise data through connectors to Microsoft 365, Google Workspace, Salesforce, HubSpot, Slack, Teams, and conversation intelligence tools, then synthesizes an objective Knownwell score for every client relationship. Teams use it to detect churn risk before a renewal conversation, surface growth opportunities across a portfolio, and track relationship health over time without manual data entry. Knownwell publishes a read-only public REST API at api.knownwell.com/ci/v1 that exposes client scores, score history, portfolios, streams, topics, priorities, notes, key people, and the weekly Red/Amber/Green alignment reads a client team files by hand, authenticated with an X-API-Key header. Platform pricing is published as a live per-client volume calculator
  rather than named tiers, with a 30-day trial and no per-seat charge. Knownwell was acquired by 2X to form a human-agentic GTM services company.
finops:
- has_sources: true
  method: derived
  name: Knownwell Finops
  primary_unit: ''
  service_category: ''
  slug: knownwell-finops
  template: true
image: https://knownwell.com/wp-content/uploads/2023/08/favicon21.svg
layout: provider
modified: '2026-10-06'
name: Knownwell
nav: Providers
network: true
overview: 'Knownwell publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alignment API, API Keys API, Clients API, and 7 more. Tagged areas include Company, Commercial Intelligence, Client Intelligence, Customer Success, and Revenue Operations.


  The Knownwell catalog on APIs.io includes 1 Spectral governance ruleset.


  Knownwell''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Knownwell Plans Pricing
  plan_count: 0
  slug: knownwell-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Knownwell Rate Limits
  slug: knownwell-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Knownwell API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 5
  slug: knownwell-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.47
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knownwell/knownwell-2026-07-25T224012.png
security:
- kind: authentication
  name: Knownwell Authentication
  slug: knownwell-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Knownwell Domain Security
  slug: knownwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Knownwell Vulnerability Disclosure
  slug: knownwell-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Knownwell Trust Center
  slug: knownwell-trust-center
  summary_line: SOC 2, Data Privacy Framework
skill_count: 4
skills:
- name: Reconcile Knownwell alignment reads against the score
  slug: knownwell-alignment-reconciliation
  url: https://artifacts.apis.io/knownwell/skills/knownwell-alignment-reconciliation.md
- name: Run a Knownwell portfolio health review
  slug: knownwell-portfolio-health-review
  url: https://artifacts.apis.io/knownwell/skills/knownwell-portfolio-health-review.md
- name: Drill into a Knownwell client's streams
  slug: knownwell-stream-drilldown
  url: https://artifacts.apis.io/knownwell/skills/knownwell-stream-drilldown.md
- name: Triage at-risk Knownwell clients
  slug: knownwell-triage-at-risk-clients
  url: https://artifacts.apis.io/knownwell/skills/knownwell-triage-at-risk-clients.md
slug: knownwell
tags:
- Company
- Commercial Intelligence
- Client Intelligence
- Customer Success
- Revenue Operations
- Professional Services
- Artificial Intelligence
- Analytics
- CRM
- Churn Risk
website: https://knownwell.com/
---
