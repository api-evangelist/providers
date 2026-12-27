---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: HummingDeck Agentic Access
  operation_count: 48
  slug: hummingdeck-agentic-access
  summary_line: 48 operations · 32 acting
api_count: 1
apis:
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Companies API from HummingDeck — 1 operation(s) for companies.
  name: HummingDeck Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Find a company by name or domain
    question: How do I find a company by its exact name?
  - id: findOrCreateCompany
    intent: Find or create a company
    question: How do I create a company if it doesn't exist yet?
  phrasing_ops: 2
  slug: hummingdeck-companies-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Contacts API from HummingDeck — 1 operation(s) for contacts.
  name: HummingDeck Contacts API
  phrasing_intents:
  - id: searchContacts
    intent: Find a contact by email
    question: How do I find a contact's profile by their email address?
  - id: findOrCreateContact
    intent: Find or create a contact
    question: How do I create a contact if they don't exist yet?
  phrasing_ops: 2
  slug: hummingdeck-contacts-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Decisions API from HummingDeck — 1 operation(s) for decisions.
  name: HummingDeck Decisions API
  phrasing_intents:
  - id: listDecisions
    intent: List recent proposal decisions
    question: What accept or decline decisions have been made on documents in my workspace?
  phrasing_ops: 1
  slug: hummingdeck-decisions-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Decks API from HummingDeck — 2 operation(s) for decks.
  name: HummingDeck Decks API
  phrasing_intents:
  - id: searchDocuments
    intent: Find documents by title
    question: How do I find a deck by its title?
  - id: uploadDocument
    intent: Upload a new document to the library
    question: How do I add a new PDF or presentation to the team library?
  - id: replaceDocument
    intent: Replace an existing document file
    question: How do I replace a document's file without losing its title or room placements?
  phrasing_ops: 3
  slug: hummingdeck-decks-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Emails API from HummingDeck — 1 operation(s) for emails.
  name: HummingDeck Emails API
  phrasing_intents:
  - id: listEmailCaptures
    intent: List recent email captures
    question: What emails have been captured into HummingDeck recently?
  phrasing_ops: 1
  slug: hummingdeck-emails-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Hooks API from HummingDeck — 2 operation(s) for hooks.
  name: HummingDeck Hooks API
  phrasing_intents:
  - id: subscribeWebhook
    intent: Subscribe a callback URL to events
    question: How does Zapier register a callback URL to receive HummingDeck events?
  - id: unsubscribeWebhook
    intent: Unsubscribe a webhook callback
    question: How does Zapier remove a webhook subscription?
  phrasing_ops: 2
  slug: hummingdeck-hooks-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Me API from HummingDeck — 1 operation(s) for me.
  name: HummingDeck Me API
  phrasing_intents:
  - id: getMe
    intent: Check my authentication and team
    question: Is my API key working?
  phrasing_ops: 1
  slug: hummingdeck-me-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Room Labels API from HummingDeck — 2 operation(s) for room labels.
  name: HummingDeck Room Labels API
  phrasing_intents:
  - id: listRoomLabels
    intent: List room labels
    question: What labels exist in my workspace?
  - id: createRoomLabel
    intent: Create a room label
    question: How do I create a label to tag rooms?
  - id: updateRoomLabel
    intent: Update a room label
    question: Can I rename or recolor an existing label?
  - id: deleteRoomLabel
    intent: Delete a room label
    question: How do I remove a label from my workspace?
  phrasing_ops: 4
  slug: hummingdeck-room-labels-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Room Views API from HummingDeck — 1 operation(s) for room views.
  name: HummingDeck Room Views API
  phrasing_intents:
  - id: listRoomViews
    intent: List room entries across the workspace
    question: Which rooms have people entered recently?
  phrasing_ops: 1
  slug: hummingdeck-room-views-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Rooms API from HummingDeck — 22 operation(s) for rooms.
  name: HummingDeck Rooms API
  phrasing_intents:
  - id: listRooms
    intent: List rooms in the workspace
    question: Which rooms exist in my workspace?
  - id: createRoom
    intent: Create a room with documents and a link
    question: How do I create a room for a company with documents and a Restricted link?
  - id: getRoom
    intent: Get a room and its items
    question: What tabs and items are in a room?
  - id: updateRoom
    intent: Rename or reassign a room
    question: How do I rename a room or change its welcome message?
  - id: listRoomLinks
    intent: List a room's audience links
    question: Who has access to a room through its audience links?
  - id: createRoomLink
    intent: Create an audience link on a room
    question: How do I create a Restricted link for a company?
  - id: updateRoomLink
    intent: Turn a room link on or off
    question: How do I turn a room link off?
  - id: archiveRoom
    intent: Archive a room
    question: How do I retire a room so its links stop working?
  phrasing_ops: 29
  slug: hummingdeck-rooms-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Shares API from HummingDeck — 1 operation(s) for shares.
  name: HummingDeck Shares API
  phrasing_intents:
  - id: createShare
    intent: Create a tracked share link
    question: How do I generate a tracked link to share a deck with someone?
  phrasing_ops: 1
  slug: hummingdeck-shares-api
- baseURL: https://app.hummingdeck.com/api/v1
  baseurl_source: declared
  description: The Views API from HummingDeck — 1 operation(s) for views.
  name: HummingDeck Views API
  phrasing_intents:
  - id: listViews
    intent: List recent document views
    question: Which documents has my team viewed recently?
  phrasing_ops: 1
  slug: hummingdeck-views-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/hummingdeck/agentic-access/hummingdeck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hummingdeck-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hummingdeck/plans/hummingdeck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hummingdeck-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hummingdeck/rules/hummingdeck-rules.yml
  title: ''
  type: Spectral
  url: rules/hummingdeck-rules.yml
- group: design
  href: https://artifacts.apis.io/hummingdeck/json-ld/hummingdeck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hummingdeck-context.jsonld
- group: design
  href: https://artifacts.apis.io/hummingdeck/vocabulary/hummingdeck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hummingdeck-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hummingdeck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hummingdeck/data-model/hummingdeck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hummingdeck-data-model.yml
- group: design
  href: https://artifacts.apis.io/hummingdeck/errors/hummingdeck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hummingdeck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hummingdeck/conformance/hummingdeck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hummingdeck-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hummingdeck/llms/hummingdeck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummingdeck-llms.txt
- group: agent
  href: https://artifacts.apis.io/hummingdeck/well-known/hummingdeck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hummingdeck-well-known.yml
- group: other
  href: https://artifacts.apis.io/hummingdeck/hosts/hummingdeck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hummingdeck-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hummingdeck.com/terms
- group: operate
  title: ''
  type: Support
  url: https://hummingdeck.com/support
- group: auth
  title: ''
  type: Security
  url: https://hummingdeck.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hummingdeck.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hummingdeck.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.hummingdeck.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://hummingdeck.com/support/getting-started
- group: company
  title: ''
  type: Blog
  url: https://hummingdeck.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://hummingdeck.com/developers/api
- group: auth
  href: https://artifacts.apis.io/hummingdeck/authentication/hummingdeck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hummingdeck-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hummingdeck/security/hummingdeck-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hummingdeck-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hummingdeck/security/hummingdeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummingdeck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hummingdeck.com
- group: commercial
  href: https://artifacts.apis.io/hummingdeck/terms/hummingdeck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hummingdeck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hummingdeck/privacy/hummingdeck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hummingdeck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hummingdeck/eligibility/hummingdeck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hummingdeck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hummingdeck/ai-preferences/hummingdeck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hummingdeck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hummingdeck/data-license/hummingdeck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hummingdeck-data-license.yml
created: '2026-10-24'
description: HummingDeck provides a secure document sharing platform with engagement analytics, enabling businesses to create digital sales rooms, mutual action plans, client portals, and investor data rooms. The service integrates with CRM, Slack, and other tools, offering analytics on document interactions, proposal tracking, and sales workflows. It targets sales teams, fundraising efforts, marketing, and HR use cases, delivering branded portals and comprehensive tracking for shared documents.
finops:
- has_sources: true
  method: derived
  name: HummingDeck Finops
  primary_unit: seat
  service_category: ''
  slug: hummingdeck-finops
  template: false
image: https://hummingdeck.com/og-image.png
json_schemas:
- name: Company
  property_count: 8
  slug: hummingdeck-company
- name: Contact
  property_count: 10
  slug: hummingdeck-contact
- name: CreateRoomLabelRequest
  property_count: 3
  slug: hummingdeck-create-room-label-request
- name: CreateRoomLinkRequest
  property_count: 15
  slug: hummingdeck-create-room-link-request
- name: CreateRoomRequest
  property_count: 13
  slug: hummingdeck-create-room-request
- name: Decision
  property_count: 7
  slug: hummingdeck-decision
- name: DeleteRoomLabelResult
  property_count: 1
  slug: hummingdeck-delete-room-label-result
- name: Document
  property_count: 9
  slug: hummingdeck-document
- name: DocumentView
  property_count: 9
  slug: hummingdeck-document-view
- name: EmailCapture
  property_count: 5
  slug: hummingdeck-email-capture
- name: RoomItem
  property_count: 14
  slug: hummingdeck-room-item
- name: RoomLabelList
  property_count: 2
  slug: hummingdeck-room-label-list
- name: RoomLabel
  property_count: 6
  slug: hummingdeck-room-label
- name: Room
  property_count: 16
  slug: hummingdeck-room
- name: RoomViewList
  property_count: 3
  slug: hummingdeck-room-view-list
- name: ShareLink
  property_count: 11
  slug: hummingdeck-share-link
- name: UpdateRoomLabelRequest
  property_count: 3
  slug: hummingdeck-update-room-label-request
- name: UploadedDocument
  property_count: 5
  slug: hummingdeck-uploaded-document
- name: UserProfile
  property_count: 5
  slug: hummingdeck-user-profile
- name: WebhookSubscription
  property_count: 1
  slug: hummingdeck-webhook-subscription
jsonld:
- class_count: 63
  name: Hummingdeck Context
  property_count: 143
  slug: hummingdeck-context
layout: provider
modified: '2026-10-24'
name: HummingDeck
nav: Providers
network: true
overview: 'HummingDeck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Companies API, Contacts API, Decisions API, and 9 more. Tagged areas include Document Sharing, Engagement Analytics, Digital Sales Rooms, Data Rooms, and Client Portals.


  The HummingDeck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HummingDeck''s developer surface includes support, pricing, getting-started guide, engineering blog, API reference, authentication, and 24 more developer resources.'
plans:
- name: HummingDeck Plans Pricing
  plan_count: 3
  slug: hummingdeck-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: HummingDeck API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 5
  slug: hummingdeck-rules
scopes:
- name: HummingDeck Scopes
  scope_count: 0
  slug: hummingdeck-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.4
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/hummingdeck/hummingdeck-2026-11-03T133542.png
security:
- kind: authentication
  name: HummingDeck Authentication
  slug: hummingdeck-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HummingDeck Domain Security
  slug: hummingdeck-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HummingDeck Vulnerability Disclosure
  slug: hummingdeck-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: hummingdeck-create-room-with-items
  slug: hummingdeck-create-room-with-items
  url: https://artifacts.apis.io/hummingdeck/skills/hummingdeck-create-room-with-items.md
slug: hummingdeck
tags:
- Document Sharing
- Engagement Analytics
- Digital Sales Rooms
- Data Rooms
- Client Portals
- Integration
- Secure Sharing
website: https://hummingdeck.com
---
