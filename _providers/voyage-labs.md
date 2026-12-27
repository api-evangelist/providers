---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Voyage Labs Agentic Access
  operation_count: 32
  slug: voyage-labs-agentic-access
  summary_line: 32 operations · 7 acting
api_count: 6
apis:
- description: A free, read-only remote MCP server over Streamable HTTP that lets Claude, ChatGPT, Codex and other MCP clients search flights and hotels with the Flights and Hotels Search API tools. It needs no acco
  name: Atlas by Voyage Labs MCP Server
  slug: atlas-mcp
- description: A keyless remote MCP server over Streamable HTTP that lets an agent list, search and read the Voyage Labs developer documentation as Markdown. It reads the docs only and never calls the APIs they desc
  name: Voyage Labs Docs MCP Server
  slug: docs-mcp
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: 'For an AI agent and the person wiring one up: tool definitions and two pages to read. None needs a key.'
  name: Voyage Labs Agents API
  slug: voyage-labs-agents-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: 'Book a flight for a traveller with only an API key: find what a booking needs, hold the seats, take payment, and read the booking until it is ticketed. Payment is the caller''s choice: a payment link t'
  name: Voyage Labs Booking API
  slug: voyage-labs-booking-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: The Health API from Voyage Labs, for health.
  name: Voyage Labs Health API
  slug: voyage-labs-health-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: The Hotels API from Voyage Labs, for hotels.
  name: Voyage Labs Hotels API
  slug: voyage-labs-hotels-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: Calls for Atlas's own services, not for partners. A partner's key is refused with 403 forbidden, and the tool definitions leave them out. Each is marked x-internal.
  name: Voyage Labs Internal API
  slug: voyage-labs-internal-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: What to expect from the service, and this key's own usage.
  name: Voyage Labs Reference API
  slug: voyage-labs-reference-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: Search a trip and read it again.
  name: Voyage Labs Search API
  slug: voyage-labs-search-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: Opened by a traveller's browser, never by an API client.
  name: Voyage Labs Traveller API
  slug: voyage-labs-traveller-api
- baseURL: https://api.voyagelabs.ai
  baseurl_source: declared
  description: The R API from Voyage Labs, for r.
  name: Voyage Labs R API
  slug: voyage-labs-r-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/voyage-labs/agentic-access/voyage-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voyage-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voyage-labs/rate-limits/voyage-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voyage-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/rules/voyage-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/voyage-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/json-ld/voyage-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voyage-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/voyage-labs/vocabulary/voyage-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voyage-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voyage-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/data-model/voyage-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voyage-labs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voyage-labs/changelog/voyage-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voyage-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/conventions/voyage-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voyage-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/conventions/voyage-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voyage-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voyage-labs/security/voyage-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voyage-labs-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.voyagelabs.ai/conventions#versions
- group: design
  href: https://artifacts.apis.io/voyage-labs/lifecycle/voyage-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voyage-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/errors/voyage-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyage-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voyage-labs/conformance/voyage-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyage-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voyage-labs/llms/voyage-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyage-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/voyage-labs/mcp/voyage-labs-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voyage-labs-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/voyage-labs/well-known/voyage-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voyage-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/voyage-labs/well-known/voyage-labs-atlas-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voyage-labs-atlas-security.txt
- group: agent
  href: https://artifacts.apis.io/voyage-labs/well-known/voyage-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voyage-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/voyage-labs/hosts/voyage-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voyage-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/voyage-labs/integrations/voyage-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voyage-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voyage-labs/vendors/voyage-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voyage-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voyage-labs/authentication/voyage-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voyage-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://voyagelabs.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.voyagelabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voyagelabs.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.voyagelabs.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voyagelabs.ai/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.voyagelabs.ai/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.voyagelabs.ai/changelog
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.voyagelabs.ai/rate-limits
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.voyagelabs.ai/errors
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.voyagelabs.ai/status
- group: start
  title: ''
  type: Console
  url: https://developer.voyagelabs.ai/console
- group: start
  title: ''
  type: SignUp
  url: https://developer.voyagelabs.ai/invite
- group: company
  title: ''
  type: Blog
  url: https://voyagelabs.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://voyagelabs.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voyagelabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyagelabs.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.voyagelabs.ai/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/voyagelabshq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@voyagelabshq
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/voyagelabshq/
- group: auth
  href: https://artifacts.apis.io/voyage-labs/security/voyage-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voyage-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voyage-labs/security/voyage-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyage-labs-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voyagelabs.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://voyagelabs.ai/privacy
created: '2026-12-24'
description: 'Voyage Labs is a travel technology company behind Atlas, an AI travel companion that plans trips across flights, hotels, restaurants and experiences on the web and over iMessage. Its developer platform offers travel search for agents: the Flights Search API and Hotels Search API return live, priced results with links to book on the airline or travel site, using X-API-Key authentication with live and test keys. It publishes OpenAPI documents, tool definitions in Anthropic and OpenAI shapes, llms.txt guides written for models, a docs MCP server, and Atlas as a free, keyless remote MCP server.'
image: https://voyagelabs.ai/icon.svg
json_schemas:
- name: AirlinesSuccess
  property_count: 2
  slug: voyage-labs-airlines-success
- name: BookingCancellationQuoteSuccess
  property_count: 2
  slug: voyage-labs-booking-cancellation-quote-success
- name: BookingCardBody
  property_count: 1
  slug: voyage-labs-booking-card-body
- name: BookingCreateBody
  property_count: 6
  slug: voyage-labs-booking-create-body
- name: Meta
  property_count: 3
  slug: voyage-labs-meta
- name: PlacesData
  property_count: 2
  slug: voyage-labs-places-data
- name: SearchBody
  property_count: 29
  slug: voyage-labs-search-body
- name: SearchData
  property_count: 9
  slug: voyage-labs-search-data
- name: SearchRequest
  property_count: 21
  slug: voyage-labs-search-request
- name: UsageData
  property_count: 5
  slug: voyage-labs-usage-data
- name: UsageSuccess
  property_count: 2
  slug: voyage-labs-usage-success
jsonld:
- class_count: 64
  name: Voyage Labs Context
  property_count: 223
  slug: voyage-labs-context
layout: provider
mcp_servers:
- description: Voyage Labs runs two first-party remote MCP servers over Streamable HTTP, both keyless. Atlas by Voyage Labs exposes read-only flight and hotel search tools backed by the Flights and Hotels Search API
  name: Voyage Labs MCP servers
  slug: voyage-labs-mcp-servers
modified: '2026-12-24'
name: Voyage Labs
nav: Providers
network: true
overview: 'Voyage Labs publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agents API, Booking API, Health API, and 8 more. Tagged areas include Company, Travel, Flights, Hotels, and Search.


  The Voyage Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voyage Labs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, developer console, signup flow, and 41 more developer resources.'
plans:
- name: Voyage Labs Plans Pricing
  plan_count: 0
  slug: voyage-labs-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 13
  name: Voyage Labs Rate Limits
  slug: voyage-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Voyage Labs API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 10
  slug: voyage-labs-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Voyage Labs Authentication
  slug: voyage-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Voyage Labs Domain Security
  slug: voyage-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Voyage Labs Vulnerability Disclosure
  slug: voyage-labs-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: book-a-flight
  slug: voyage-labs-book-a-flight
  url: https://artifacts.apis.io/voyage-labs/skills/voyage-labs-book-a-flight.md
- name: search-flights
  slug: voyage-labs-search-flights
  url: https://artifacts.apis.io/voyage-labs/skills/voyage-labs-search-flights.md
- name: search-hotels
  slug: voyage-labs-search-hotels
  url: https://artifacts.apis.io/voyage-labs/skills/voyage-labs-search-hotels.md
slug: voyage-labs
tags:
- Company
- Travel
- Flights
- Hotels
- Search
- AI Agents
- MCP
- Travel Booking
website: https://voyagelabs.ai/
---
