---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: noerrands-com Agentic Access
  operation_count: 76
  slug: noerrands-com-agentic-access
  summary_line: 76 operations · 39 acting
api_count: 8
apis:
- baseURL: https://api.noerrands.com/c/booking
  baseurl_source: declared
  description: Appointments
  name: noerrands-com Booking API
  phrasing_intents:
  - id: search_providers
    intent: Find bookable providers by service and location
    question: Which hair salons or massage therapists are bookable near me?
  - id: list_services
    intent: List bookable services for a provider
    question: What services does a particular provider offer?
  - id: get_availability
    intent: Get open appointment slots for a service
    question: When are open slots for a service at a provider?
  - id: create_booking
    intent: Book an appointment with a provider
    question: How do I book a haircut with a specific stylist?
  - id: list_my_bookings
    intent: List my bookings
    question: What appointments have I booked?
  - id: get_booking
    intent: Get one of my bookings
    question: Has my booking been accepted yet?
  - id: cancel_booking
    intent: Cancel a booking
    question: Can I cancel an appointment I booked?
  - id: delete_my_data
    intent: Delete my account and data
    question: Can I delete my account and all my data?
  phrasing_ops: 8
  slug: noerrands-com-booking-api
- baseURL: https://api.noerrands.com/c/cards
  baseurl_source: declared
  description: Greeting cards
  name: noerrands-com Cards API
  phrasing_intents:
  - id: list_card_designs
    intent: Browse greeting card designs
    question: What handwritten and printed cards are available for a birthday?
  - id: list_handwriting_styles
    intent: Browse handwriting styles for cards
    question: Which handwriting styles can a handwritten card be written in?
  - id: preview_card
    intent: Preview a card before sending
    question: How much will it cost to mail a card with a given message and recipient?
  - id: send_card
    intent: Mail a card from a quote
    question: How do I actually mail the card I previewed?
  - id: list_cards
    intent: List sent cards
    question: Which cards have I sent recently?
  - id: get_card
    intent: Get a sent card's status
    question: Has my card been mailed yet?
  - id: cancel_card
    intent: Cancel a scheduled card
    question: Can I cancel a card I scheduled for a later date?
  - id: get_balance
    intent: Check prepaid credit balance
    question: How many credits are left on my account?
  phrasing_ops: 10
  slug: noerrands-com-cards-api
- baseURL: https://api.noerrands.com/c/fax
  baseurl_source: declared
  description: Faxing
  name: noerrands-com Fax API
  phrasing_intents:
  - id: estimate_fax_cost
    intent: Estimate the cost of a fax
    question: How many credits will a fax cost before I send it?
  - id: send_fax
    intent: Send a fax to a number
    question: How do I send a PDF to a US fax number?
  - id: list_faxes
    intent: List sent faxes
    question: What faxes have I sent recently?
  - id: get_fax_status
    intent: Check a fax's transmission status
    question: Did my fax go through?
  - id: get_balance
    intent: Check prepaid credit balances
    question: How much prepaid credit do I have left?
  - id: create_topup_link
    intent: Buy more fax credit
    question: How do I buy a fax bundle?
  - id: delete_my_data
    intent: Delete my account and data
    question: How do I erase all my personal data and close my account?
  phrasing_ops: 7
  slug: noerrands-com-fax-api
- baseURL: https://api.noerrands.com/c/mail
  baseurl_source: declared
  description: Physical mail
  name: noerrands-com Mail API
  phrasing_intents:
  - id: verify_address
    intent: Check a US address against USPS
    question: Is this US address valid and normalized?
  - id: estimate_cost
    intent: Quote the cost of a letter or postcard
    question: How many credits will a letter cost before I send it?
  - id: send_letter
    intent: Mail a physical letter
    question: How do I mail a letter to someone's home address?
  - id: send_postcard
    intent: Mail a physical postcard
    question: Can I mail a postcard with a photo on the front?
  - id: get_mail_status
    intent: Check the status of a mailed piece
    question: Has my letter been delivered yet?
  - id: list_sent_mail
    intent: List sent mail
    question: What letters and postcards have I sent?
  - id: get_balance
    intent: Check my prepaid credit balance
    question: How many credits do I have left?
  - id: create_topup_link
    intent: Create a top-up link for credits
    question: How do I buy more credits to keep mailing?
  phrasing_ops: 10
  slug: noerrands-com-mail-api
- baseURL: https://api.noerrands.com/c/prints
  baseurl_source: declared
  description: Photo prints, canvas, custom T-shirts and mugs
  name: noerrands-com Prints API
  phrasing_intents:
  - id: list_print_products
    intent: List products that can be printed
    question: What sizes and products can I order prints on?
  - id: upload_print_image
    intent: Upload a photo to print
    question: How do I upload a photo that has no public URL before quoting prints?
  - id: quote_prints
    intent: Quote a print order
    question: How much will it cost to print several photos on shirts and mugs?
  - id: order_prints
    intent: Place a print order from a quote
    question: How do I turn a print quote into real prints?
  - id: list_print_orders
    intent: List print orders
    question: Which print orders have I placed recently?
  - id: get_print_order
    intent: Get a print order
    question: Has my print order shipped yet?
  - id: cancel_print_order
    intent: Cancel a print order
    question: Can I cancel a print order before it starts printing?
  - id: get_balance
    intent: Check the general credit balance
    question: How many credits are left on my account?
  phrasing_ops: 10
  slug: noerrands-com-prints-api
- baseURL: https://api.noerrands.com/c/ship
  baseurl_source: declared
  description: Shipping labels, pickups and tracking
  name: noerrands-com Ship API
  phrasing_intents:
  - id: get_shipping_rates
    intent: Quote shipping rates for a package
    question: How much will it cost to ship a package from my store to a customer?
  - id: buy_label
    intent: Buy a shipping label for a quote
    question: How do I buy the actual postage for a shipping quote I approved?
  - id: create_return_label
    intent: Buy a return shipping label
    question: How do I buy a return label for a customer's return?
  - id: get_shipment
    intent: Get a shipping label's tracking status
    question: Has my customer's package been delivered yet?
  - id: list_shipments
    intent: List my shipping labels
    question: What packages have I shipped recently?
  - id: track_package
    intent: Track a package by tracking number
    question: Where is a package my customer shipped?
  - id: void_label
    intent: Void an unused shipping label
    question: How do I get a refund for a label I never used?
  - id: get_pickup_options
    intent: Get pickup options for a shipped label
    question: Can a carrier pick up my shipped package at my address?
  phrasing_ops: 13
  slug: noerrands-com-ship-api
- baseURL: https://api.noerrands.com/c/sign
  baseurl_source: declared
  description: Electronic signature envelopes
  name: noerrands-com Sign API
  phrasing_intents:
  - id: create_envelope
    intent: Create an envelope and get a quote
    question: How do I create a new envelope and get a price quote before sending?
  - id: list_envelopes
    intent: List envelopes
    question: Which envelopes have I created, newest first?
  - id: send_envelope
    intent: Send an envelope and open signing links
    question: How do I send an envelope once I've approved the quote?
  - id: get_envelope
    intent: Get an envelope's status
    question: Has everyone signed my envelope yet?
  - id: delete_envelope
    intent: Delete an envelope
    question: How do I delete an envelope's documents and personal data permanently?
  - id: remind_signer
    intent: Remind a signer with a fresh link
    question: How do I send a reminder to a signer who hasn't signed yet?
  - id: void_envelope
    intent: Void an envelope
    question: How do I cancel an envelope so all signing links stop working?
  - id: get_signed_document
    intent: Download the signed document
    question: How do I download the final signed PDF of an envelope?
  phrasing_ops: 11
  slug: noerrands-com-sign-api
- baseURL: https://api.noerrands.com/c/tables
  baseurl_source: declared
  description: Restaurant table requests
  name: noerrands-com Tables API
  phrasing_intents:
  - id: request_table
    intent: Request a table at a restaurant
    question: How do I ask a restaurant to hold a table for me by phone?
  - id: list_table_requests
    intent: List my table requests
    question: What table requests have I sent?
  - id: get_table_request
    intent: Check a table request's status
    question: Has the restaurant answered my table request?
  - id: cancel_table_request
    intent: Cancel a table request
    question: How do I withdraw a table request before the restaurant answers?
  - id: get_balance
    intent: Check my prepaid credit balance
    question: How much prepaid credit do I have left?
  - id: create_topup_link
    intent: Buy credit or a fax bundle
    question: How do I buy more general credit for the other connectors?
  - id: delete_my_data
    intent: Delete my account and data
    question: How do I erase all my personal data and close my account?
  phrasing_ops: 7
  slug: noerrands-com-tables-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/noerrands-com/capabilities/noerrands-com-capability-edges.yml
  title: noerrands-com Business Capability Map
  type: CapabilityMap
  url: capabilities/noerrands-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/noerrands-com/agentic-access/noerrands-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noerrands-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/noerrands-com/rate-limits/noerrands-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noerrands-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/rules/noerrands-com-rules.yml
  title: ''
  type: Spectral
  url: rules/noerrands-com-rules.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/json-ld/noerrands-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noerrands-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/noerrands-com/vocabulary/noerrands-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noerrands-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/noerrands-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/data-model/noerrands-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noerrands-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/conventions/noerrands-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/noerrands-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/conventions/noerrands-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noerrands-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noerrands-com/authentication/noerrands-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noerrands-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noerrands-com/scopes/noerrands-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noerrands-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/errors/noerrands-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noerrands-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noerrands-com/conformance/noerrands-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noerrands-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noerrands-com/llms/noerrands-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noerrands-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/noerrands-com/mcp/noerrands-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noerrands-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/noerrands-com/well-known/noerrands-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noerrands-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/noerrands-com/hosts/noerrands-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noerrands-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/noerrands-com/vendors/noerrands-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noerrands-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/noerrands-com/security/noerrands-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noerrands-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noerrands.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://noerrands.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://noerrands.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://noerrands.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://noerrands.com/get-key/
- group: operate
  title: ''
  type: Support
  url: https://noerrands.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://noerrands.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noerrands.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noerrands.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://noerrands.com/get-key/
- group: commercial
  href: https://artifacts.apis.io/noerrands-com/terms/noerrands-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noerrands-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noerrands-com/privacy/noerrands-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noerrands-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noerrands-com/eligibility/noerrands-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noerrands-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noerrands-com/ai-preferences/noerrands-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noerrands-com-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.noerrands.com/mcp
  - status: 200
    url: https://noerrands.com/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: No Errands offers an AI‑driven service platform that lets developers programmatically request real‑world tasks such as mailing letters or postcards, sending faxes, booking appointments, reserving restaurant tables, creating shipping or return labels, printing and posting photos, sending greeting cards, arranging same‑day courier deliveries, and obtaining document signatures. Users obtain an API key, embed a single prompt into their AI agent, and the platform handles the logistics, providing a seamless bridge between digital assistants and physical services. This unified API abstracts complex physical workflows into simple programmable calls, empowering AI‑enabled applications to act in the real world without manual handling.
image: https://noerrands.com/og.png
jsonld:
- class_count: 7
  name: Noerrands Com Context
  property_count: 17
  slug: noerrands-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.noerrands.com.
  name: noerrands-com MCP Server
  slug: noerrands-com-mcp-yml
modified: '2026-10-29'
name: noerrands-com
nav: Providers
network: true
overview: 'noerrands-com publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Booking API, Cards API, Fax API, and 5 more. Tagged areas include Company, Artificial Intelligence, Automation, Productivity, and Messaging.


  The noerrands-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  noerrands-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 27 more developer resources.'
plans:
- name: noerrands-com Plans Pricing
  plan_count: 0
  slug: noerrands-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: noerrands-com Rate Limits
  slug: noerrands-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: noerrands-com API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: noerrands-com-rules
scopes:
- name: noerrands-com Scopes
  scope_count: 2
  slug: noerrands-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.55
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 59.8
    discoverability: 80.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/noerrands-com/noerrands-com-2026-11-03T140246.png
security:
- kind: authentication
  name: noerrands-com Authentication
  slug: noerrands-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: noerrands-com Domain Security
  slug: noerrands-com-domain-security
  summary_line: TLSv1.3
skill_count: 8
skills:
- name: noerrands-com-booking-skill
  slug: noerrands-com-booking-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-booking-skill.md
- name: noerrands-com-cards-skill
  slug: noerrands-com-cards-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-cards-skill.md
- name: noerrands-com-fax-skill
  slug: noerrands-com-fax-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-fax-skill.md
- name: noerrands-com-mail-skill
  slug: noerrands-com-mail-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-mail-skill.md
- name: noerrands-com-prints-skill
  slug: noerrands-com-prints-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-prints-skill.md
- name: noerrands-com-ship-skill
  slug: noerrands-com-ship-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-ship-skill.md
- name: noerrands-com-sign-skill
  slug: noerrands-com-sign-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-sign-skill.md
- name: noerrands-com-tables-skill
  slug: noerrands-com-tables-skill
  url: https://artifacts.apis.io/noerrands-com/skills/noerrands-com-tables-skill.md
slug: noerrands-com
tags:
- Company
- Artificial Intelligence
- Automation
- Productivity
- Messaging
website: https://noerrands.com/
---
