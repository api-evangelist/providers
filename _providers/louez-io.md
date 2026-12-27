---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 1
  name: Louez Agentic Access
  operation_count: 133
  slug: louez-io-agentic-access
  summary_line: 133 operations · 86 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server that lets Claude, ChatGPT and other MCP clients run a Louez store with 100+ tools, authenticated with OAuth (no API key), per louez.io/en/features/ai-agents.
  name: Louez MCP Server
  slug: louez-mcp-server
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: The Louez account the API key acts for.
  name: Louez Account API
  slug: louez-io-account-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: What Louez bills the store, and the card Louez bills.
  name: Louez Billing API
  slug: louez-io-billing-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: How the store groups its products, with their images and their order.
  name: Louez Categories API
  slug: louez-io-categories-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'Steps only a person can take in their browser, such as Stripe''s identity checks, adding a billing card, or approving a write that needs the approval of the key''s owner: the operation that starts one r'
  name: Louez Handoffs API
  slug: louez-io-handoffs-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'What needs the store''s attention, such as booking requests to answer, late returns, failed payments or messages that did not go out: read what is new since a cursor, and mark items handled.'
  name: Louez Inbox API
  slug: louez-io-inbox-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'Work Louez runs in the background, such as an AI photo enhancement: where it stands, and its result.'
  name: Louez Jobs API
  slug: louez-io-jobs-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The store''s public site: its address, its appearance and its images.'
  name: Louez Online store API
  slug: louez-io-online-store-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The store''s local partners, such as campsites and hotels that send customers through their own link, and their monthly statements: what each booking earns them and what the store owes.'
  name: Louez Partners API
  slug: louez-io-partners-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The payments, deposit returns and refunds given by hand recorded on a reservation: record one, delete one recorded by mistake, or list the deposits still to give back past the store''s deadline.'
  name: Louez Payments API
  slug: louez-io-payments-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'What the store rents: its products, their prices, photos and status, their order, and what happened to each.'
  name: Louez Products API
  slug: louez-io-products-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'Rental requests, quotes and bookings, from the request to the return: list and read them, follow the calendar, the planning and what is due or late, change their status, cancel them and keep notes on '
  name: Louez Reservations API
  slug: louez-io-reservations-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: One search across the store's products, reservations and customers, as the dashboard's search bar does.
  name: Louez Search API
  slug: louez-io-search-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: Prices that replace a product's own rates on the days of a season.
  name: Louez Seasonal pricing API
  slug: louez-io-seasonal-pricing-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'How the store runs: its information, company and legal details, legal texts, reservation rules, business hours, delivery, pickup points and taxes.'
  name: Louez Settings API
  slug: louez-io-settings-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The store''s figures: its dashboard''s, its revenue over a period, and how each product performs.'
  name: Louez Statistics API
  slug: louez-io-statistics-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The stores within reach, a new one, and the launch of a store: what it still lacks before customers can book, and putting it online.'
  name: Louez Stores API
  slug: louez-io-stores-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The store''s Stripe account, through which customers pay online: connect it, open its Stripe dashboard and refresh its status.'
  name: Louez Stripe API
  slug: louez-io-stripe-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: The people who work in the store, and the invitations to join it.
  name: Louez Team API
  slug: louez-io-team-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: 'The tracked items of a product, each with its own identifier: their details and history, downtime for repair or maintenance, and retiring a unit for good.'
  name: Louez Units API
  slug: louez-io-units-api
- baseURL: https://app.louez.io/api/v1
  baseurl_source: declared
  description: The options products come in, such as size or colour, shared by the store's products, and their values.
  name: Louez Variants API
  slug: louez-io-variants-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/louez-io/agentic-access/louez-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/louez-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/louez-io/rate-limits/louez-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/louez-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/louez-io/plans/louez-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/louez-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/louez-io/rules/louez-io-rules.yml
  title: ''
  type: Spectral
  url: rules/louez-io-rules.yml
- group: design
  href: https://artifacts.apis.io/louez-io/json-ld/louez-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/louez-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/louez-io/vocabulary/louez-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/louez-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/louez-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/louez-io/data-model/louez-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/louez-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/louez-io/changelog/louez-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/louez-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/louez-io/conventions/louez-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/louez-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/louez-io/conventions/louez-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/louez-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/louez-io/lifecycle/louez-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/louez-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/louez-io/lifecycle/louez-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/louez-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/louez-io/errors/louez-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/louez-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/louez-io/errors/louez-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/louez-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/louez-io/conformance/louez-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/louez-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/louez-io/overlays/louez-io-louez-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/louez-io-louez-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/louez-io/llms/louez-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/louez-io-llms.txt
- group: build
  href: https://artifacts.apis.io/louez-io/mcp/louez-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/louez-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/louez-io/mcp/louez-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/louez-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/louez-io/well-known/louez-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/louez-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/louez-io/hosts/louez-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/louez-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/louez-io/integrations/louez-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/louez-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/louez-io/vendors/louez-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/louez-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/louez-io/authentication/louez-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/louez-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/louez-io/security/louez-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/louez-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://louez.io/
- group: docs
  title: ''
  type: Documentation
  url: https://louez.io/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://app.louez.io/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://louez.io/en/guides/start-a-rental-business
- group: operate
  title: ''
  type: Support
  url: https://louez.io/en/contact
- group: operate
  title: ''
  type: FAQ
  url: https://louez.io/en/faq
- group: company
  title: ''
  type: Blog
  url: https://louez.io/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://louez.io/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Synapsr
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Synapsr/Louez
- group: commercial
  title: ''
  type: Pricing
  url: https://louez.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.louez.io/signup?locale=en
- group: start
  title: ''
  type: Login
  url: https://app.louez.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://louez.io/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://louez.io/en/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.louez.io/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://louez.io/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/louez-io
- group: other
  title: ''
  type: X
  url: https://x.com/louez_io
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.louez.io/api/mcp
  - status: 401
    url: https://bicy-dijon.louez.io/api/mcp
  - status: 401
    url: https://bloom.louez.io/api/mcp
  - status: 200
    url: https://louez.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Louez (Louez.io) is a French equipment rental management platform: an online rental storefront, live stock and booking management, payments and card deposits through Stripe, and rental contracts with e-signature. It runs as a hosted SaaS at app.louez.io with data hosted in France, or self-hosted from its open-source code under the GNU AGPLv3. It publishes a beta REST API with an OpenAPI document and a remote MCP server so AI agents such as Claude and ChatGPT can run a rental store.'
image: https://louez.io/en/opengraph-image?v=da-20261219-904631432650
jsonld:
- class_count: 1
  name: Louez Io Context
  property_count: 5
  slug: louez-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.louez.io over streamable HTTP requiring OAuth; 139 tools listed.
  name: Louez MCP Server
  slug: louez
modified: '2026-12-24'
name: Louez
nav: Providers
network: true
overview: 'Louez publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account API, Billing API, Categories API, and 18 more. Tagged areas include Company, Equipment Rental, Rental Management, Software-as-a-Service, and Booking.


  The Louez catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Louez''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, FAQ, and 38 more developer resources.'
plans:
- name: Louez Plans Pricing
  plan_count: 4
  slug: louez-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Louez Rate Limits
  slug: louez-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Louez API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: louez-io-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.67
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 69.0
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
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Louez Authentication
  slug: louez-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Louez Domain Security
  slug: louez-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: daily-briefing
  slug: louez-io-daily-briefing
  url: https://artifacts.apis.io/louez-io/skills/louez-io-daily-briefing.md
- name: get-started
  slug: louez-io-get-started
  url: https://artifacts.apis.io/louez-io/skills/louez-io-get-started.md
- name: launch-store
  slug: louez-io-launch-store
  url: https://artifacts.apis.io/louez-io/skills/louez-io-launch-store.md
slug: louez-io
tags:
- Company
- Equipment Rental
- Rental Management
- Software-as-a-Service
- Booking
- Payments
- E-Signature
- Open Source
- MCP
website: https://louez.io/
---
