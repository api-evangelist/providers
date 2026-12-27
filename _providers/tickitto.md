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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Tickitto Agentic Access
  operation_count: 22
  slug: tickitto-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Authentication API from Tickitto — 1 operation(s) for authentication.
  name: Tickitto Authentication API
  slug: tickitto-authentication-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Availability API from Tickitto — 1 operation(s) for availability.
  name: Tickitto Availability API
  slug: tickitto-availability-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Basket API from Tickitto — 10 operation(s) for basket.
  name: Tickitto Basket API
  slug: tickitto-basket-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Events API from Tickitto — 2 operation(s) for events.
  name: Tickitto Events API
  slug: tickitto-events-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Metadata API from Tickitto — 1 operation(s) for metadata.
  name: Tickitto Metadata API
  slug: tickitto-metadata-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Search API from Tickitto — 2 operation(s) for search.
  name: Tickitto Search API
  slug: tickitto-search-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The System Status API from Tickitto — 1 operation(s) for system status.
  name: Tickitto System Status API
  slug: tickitto-system-status-api
- baseURL: https://tickitto.tech/api
  baseurl_source: declared
  description: The Webhooks API from Tickitto — 2 operation(s) for webhooks.
  name: Tickitto Webhooks API
  slug: tickitto-webhooks-api
arazzos:
- description: Create a basket, search inventory, fetch availability, add a ticket, and check out.
  name: Tickitto — Search to Checkout
  slug: tickitto-search-to-checkout
artifact_total: 23
asyncapis:
- description: ''
  name: Tickitto Webhooks
  slug: tickitto-webhooks
collections:
- collection_type: open
  name: Authentication API
  slug: open-tickitto-authentication-api
- collection_type: open
  name: Authentication Availability API
  slug: open-tickitto-availability-api
- collection_type: open
  name: Authentication Basket API
  slug: open-tickitto-basket-api
- collection_type: open
  name: Authentication Events API
  slug: open-tickitto-events-api
- collection_type: open
  name: Authentication Metadata API
  slug: open-tickitto-metadata-api
- collection_type: open
  name: Authentication Search API
  slug: open-tickitto-search-api
- collection_type: open
  name: Authentication System Status API
  slug: open-tickitto-system-status-api
- collection_type: open
  name: Authentication Webhooks API
  slug: open-tickitto-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/tickitto/overlays/tickitto-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tickitto-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tickitto.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tickitto.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tickitto.com/key-principles/overview
- group: auth
  href: https://artifacts.apis.io/tickitto/authentication/tickitto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickitto-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tickitto/agentic-access/tickitto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickitto-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tickitto/errors/tickitto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickitto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickitto/conventions/tickitto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickitto-conventions.yml
- group: design
  href: https://artifacts.apis.io/tickitto/data-model/tickitto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickitto-data-model.yml
- group: design
  href: https://artifacts.apis.io/tickitto/lifecycle/tickitto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tickitto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickitto/conformance/tickitto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickitto-conformance.yml
- group: design
  href: https://artifacts.apis.io/tickitto/components/tickitto-components.yml
  title: ''
  type: Components
  url: components/tickitto-components.yml
- group: start
  href: https://artifacts.apis.io/tickitto/sandbox/tickitto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tickitto-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/tickitto/mcp/tickitto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tickitto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tickitto/llms/tickitto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickitto-llms.txt
- group: agent
  href: https://artifacts.apis.io/tickitto/well-known/tickitto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickitto-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tickitto/security/tickitto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickitto-domain-security.yml
- group: design
  href: https://artifacts.apis.io/tickitto/asyncapi/tickitto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tickitto-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tickitto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickitto/arazzo/tickitto-search-to-checkout.yml
  title: Search to Checkout
  type: Arazzo
  url: arazzo/tickitto-search-to-checkout.yml
- group: company
  title: ''
  type: Blog
  url: https://tickitto.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickitto.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickitto.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://tickitto.com
- group: commercial
  href: https://artifacts.apis.io/tickitto/terms/tickitto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickitto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickitto/privacy/tickitto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickitto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tickitto/eligibility/tickitto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tickitto-eligibility.yml
created: '2026-07-17'
description: 'Tickitto is a London-based B2B ticketing marketplace that lets brands and platforms sell event tickets to their own customers through a single, fully transactional REST API. Its curated inventory spans 90,000+ events globally, mixing one-off sporting and music events with ongoing experiences, attractions, and tours. Tickitto positions itself as a marketplace rather than a channel manager: distributors keep their customer relationship and data while Tickitto tracks commission through a real-time dashboard. The API is availability-aware, organised around events, availability instances, and baskets, and ships an embeddable, white-labelable Ticket Selection Widget that renders event-specific UI (interactive seating maps, calendar dates, and time slots) so integrators avoid orchestrating multiple calls or building bespoke selection front-ends. Tickitto is backed by Seedcamp.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tickitto.png
layout: provider
modified: '2026-07-21'
name: Tickitto
nav: Providers
network: true
overview: 'Tickitto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Availability API, Basket API, and 5 more. Tagged areas include Company, Ticketing, Event, Marketplace, and Travel & Experiences.


  The Tickitto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tickitto''s developer surface includes documentation, API reference, authentication, sandbox, engineering blog, and 22 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tickitto API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 10
  slug: tickitto-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tickitto/tickitto-2026-09-02T163709.png
security:
- kind: authentication
  name: Tickitto Authentication
  slug: tickitto-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tickitto Domain Security
  slug: tickitto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Sell an event ticket with Tickitto
  slug: tickitto-sell-a-ticket
  url: https://artifacts.apis.io/tickitto/skills/tickitto-sell-a-ticket.md
slug: tickitto
tags:
- Company
- Ticketing
- Event
- Marketplace
- Travel & Experiences
- Entertainment
- Payments
- Commerce
website: https://tickitto.com
---
