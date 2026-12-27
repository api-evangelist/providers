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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: placestack-com Agentic Access
  operation_count: 43
  slug: placestack-com-agentic-access
  summary_line: 43 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: The credential making the request, its scopes and its credit balance.
  name: placestack-com Account API
  phrasing_intents:
  - id: whoami
    intent: Check my API key's organization and balance
    question: Which organization and plan does my API key belong to?
  phrasing_ops: 1
  slug: placestack-com-account-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: 'Zoning and development cases: rezonings, variances, special uses, subdivisions and site plans, with their decisions.'
  name: placestack-com Case API
  phrasing_intents:
  - id: search_case
    intent: Search zoning and development cases
    question: How do I find rezonings, variances and special-use permits in a city?
  - id: get_case
    intent: Get a zoning case
    question: What parcels, addresses and parties are in a zoning case?
  phrasing_ops: 2
  slug: placestack-com-case-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Permits and cases filed on monitored places, as events. Each is also sent to webhooks subscribed to its type.
  name: placestack-com Event API
  phrasing_intents:
  - id: list_event
    intent: List permits and cases filed on monitored places
    question: What permits and cases have been filed on places I'm monitoring?
  - id: get_event
    intent: Retrieve an event
    question: What does a specific event record contain?
  phrasing_ops: 2
  slug: placestack-com-event-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: States, counties, cities and towns, with their identifiers, boundaries and data coverage.
  name: placestack-com Jurisdiction API
  phrasing_intents:
  - id: list_jurisdiction
    intent: Find counties, cities and towns
    question: Which counties and cities are in a state or county?
  - id: get_jurisdiction
    intent: Get a jurisdiction's coverage
    question: What data is available for a county or city?
  phrasing_ops: 2
  slug: placestack-com-jurisdiction-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: 'Named lists of saved places: sites, towns and counties, ZIP codes and areas.'
  name: placestack-com List API
  phrasing_intents:
  - id: list_saved_list
    intent: List my saved lists
    question: Which lists have I saved for parcels and places?
  - id: post_saved_list
    intent: Create a saved list
    question: How do I save a list of parcels and places?
  - id: get_saved_list
    intent: Get a saved list
    question: How many items are in a saved list?
  - id: patch_saved_list
    intent: Rename a saved list
    question: Can I rename a saved list?
  - id: delete_saved_list
    intent: Delete a saved list
    question: How do I delete a saved list and everything in it?
  - id: list_saved_list_item
    intent: List the items in a saved list
    question: What sites, jurisdictions or ZIP codes are in one of my saved lists?
  - id: post_saved_list_item
    intent: Add items to a saved list
    question: How do I add a ZIP code or area to a saved list?
  - id: get_saved_list_item
    intent: Get an item in a saved list
    question: What status and notes does an item in my list have?
  phrasing_ops: 11
  slug: placestack-com-list-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Monitors on lists, which produce events about the places on a list.
  name: placestack-com Monitor API
  phrasing_intents:
  - id: list_monitor
    intent: List parcel and zoning monitors
    question: Which lists am I monitoring for permits and cases?
  - id: post_monitor
    intent: Watch a list for permits and cases
    question: How do I get permit and case events for a list?
  - id: get_monitor
    intent: Get a monitor's settings
    question: Is my monitor active and which list does it watch?
  - id: patch_monitor
    intent: Pause, resume or change a monitor
    question: How do I pause a monitor so it stops reporting events?
  - id: delete_monitor
    intent: Delete a monitor
    question: How do I stop a monitor without deleting its list?
  phrasing_ops: 5
  slug: placestack-com-monitor-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Parcels, with owners, assessed values, buildings, sales and boundaries. Search by address, parcel number, point or area.
  name: placestack-com Parcel API
  phrasing_intents:
  - id: list_parcel
    intent: Search parcels by address or point
    question: How do I find a parcel by its address?
  - id: create_parcel_batch
    intent: Resolve many parcels in one batch
    question: Can I look up a batch of parcels by address or point in a single request?
  - id: get_parcel
    intent: Retrieve a parcel and its details
    question: How do I get the owners, buildings and sale history of one parcel?
  phrasing_ops: 3
  slug: placestack-com-parcel-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Building and trade permits, with their decisions.
  name: placestack-com Permit API
  phrasing_intents:
  - id: search_permit
    intent: Search building and trade permits
    question: How do I find building permits issued in a county?
  - id: get_permit
    intent: Retrieve a permit
    question: What parcels and parties are on a permit?
  phrasing_ops: 2
  slug: placestack-com-permit-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: 'Matches for typed text, for search-as-you-type: jurisdictions, addresses and parcel numbers.'
  name: placestack-com Suggestion API
  phrasing_intents:
  - id: list_suggestion
    intent: Suggest addresses, parcels or jurisdictions as I type
    question: How do I autocomplete a typed address or parcel number?
  phrasing_ops: 1
  slug: placestack-com-suggestion-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Requests, credits spent and the credit balance.
  name: placestack-com Usage API
  phrasing_intents:
  - id: read_usage
    intent: Show API usage and credits used
    question: How many requests and credits have I used this period?
  - id: read_credit
    intent: Check my credit balance and grants
    question: What is my current credit balance?
  - id: list_request
    intent: List requests made to the API
    question: Which requests did my API key make to the v1 endpoints?
  phrasing_ops: 3
  slug: placestack-com-usage-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Webhooks, their deliveries and test events.
  name: placestack-com Webhook API
  phrasing_intents:
  - id: list_event_type
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: list_webhook
    intent: List webhooks
    question: Which webhooks have I set up?
  - id: post_webhook
    intent: Create a webhook
    question: How do I send webhook events to my own URL?
  - id: get_webhook
    intent: Retrieve a webhook
    question: What URL and event types does a webhook use?
  - id: patch_webhook
    intent: Update a webhook
    question: How do I change a webhook's URL?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: list_delivery
    intent: List a webhook's deliveries
    question: Which deliveries has a webhook received?
  - id: post_delivery
    intent: Send a test delivery
    question: How do I test a webhook receives events?
  phrasing_ops: 9
  slug: placestack-com-webhook-api
- baseURL: https://api.placestack.com
  baseurl_source: declared
  description: Zoning classifications, with the uses each allows and its dimensional standards, cited to the ordinance.
  name: placestack-com Zoning API
  phrasing_intents:
  - id: search_zoning
    intent: Find zoning classifications for a place
    question: What zoning classification applies to a house at a street address?
  - id: get_zoning
    intent: Get one zoning classification
    question: What ordinances adopted a specific zoning classification and when does it apply?
  phrasing_ops: 2
  slug: placestack-com-zoning-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/placestack-com/capabilities/placestack-com-capability-edges.yml
  title: placestack-com Business Capability Map
  type: CapabilityMap
  url: capabilities/placestack-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/placestack-com/agentic-access/placestack-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placestack-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/placestack-com/rules/placestack-com-rules.yml
  title: ''
  type: Spectral
  url: rules/placestack-com-rules.yml
- group: design
  href: https://artifacts.apis.io/placestack-com/json-ld/placestack-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/placestack-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/placestack-com/vocabulary/placestack-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/placestack-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/placestack-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/placestack-com/data-model/placestack-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placestack-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/placestack-com/errors/placestack-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/placestack-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/placestack-com/conformance/placestack-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placestack-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/placestack-com/llms/placestack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/placestack-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/placestack-com/well-known/placestack-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/placestack-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/placestack-com/hosts/placestack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/placestack-com-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.placestack.com/developer/key
- group: auth
  href: https://artifacts.apis.io/placestack-com/authentication/placestack-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placestack-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/placestack-com/security/placestack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placestack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placestack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://placestack.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://placestack.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://placestack.com/docs
- group: operate
  title: ''
  type: Support
  url: https://placestack.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://placestack.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placestack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placestack.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://placestack.com/contact
- group: commercial
  href: https://artifacts.apis.io/placestack-com/terms/placestack-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/placestack-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/placestack-com/privacy/placestack-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/placestack-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/placestack-com/eligibility/placestack-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/placestack-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/placestack-com/ai-preferences/placestack-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/placestack-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/placestack-com/data-license/placestack-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/placestack-com-data-license.yml
created: '2026-10-30'
description: Placestack provides a comprehensive parcel, permit, and zoning data API for U.S. addresses. It offers an Explorer UI, a RESTful API, and an MCP server designed for AI agents, delivering property ownership, sales history, building permits, zoning regulations, and decision records.
image: https://placestack.com/opengraph-image
json_schemas:
- name: Case
  property_count: 19
  slug: placestack-com-case
- name: Collection[Event]
  property_count: 6
  slug: placestack-com-collection-event
- name: Collection[Jurisdiction]
  property_count: 6
  slug: placestack-com-collection-jurisdiction
- name: Collection[Monitor]
  property_count: 6
  slug: placestack-com-collection-monitor
- name: Collection[Request]
  property_count: 6
  slug: placestack-com-collection-request
- name: Collection[Suggestion]
  property_count: 6
  slug: placestack-com-collection-suggestion
- name: Credential
  property_count: 11
  slug: placestack-com-credential
- name: CreditView
  property_count: 6
  slug: placestack-com-credit-view
- name: Delivery
  property_count: 18
  slug: placestack-com-delivery
- name: Event
  property_count: 6
  slug: placestack-com-event
- name: JurisdictionFeatureCollection
  property_count: 5
  slug: placestack-com-jurisdiction-feature-collection
- name: JurisdictionFeature
  property_count: 4
  slug: placestack-com-jurisdiction-feature
- name: Jurisdiction
  property_count: 18
  slug: placestack-com-jurisdiction
- name: MonitorBody
  property_count: 4
  slug: placestack-com-monitor-body
- name: MonitorPatch
  property_count: 3
  slug: placestack-com-monitor-patch
- name: Monitor
  property_count: 9
  slug: placestack-com-monitor
- name: Parcel
  property_count: 20
  slug: placestack-com-parcel
- name: Permit
  property_count: 19
  slug: placestack-com-permit
- name: SavedListItem
  property_count: 19
  slug: placestack-com-saved-list-item
- name: UsageSummary
  property_count: 12
  slug: placestack-com-usage-summary
- name: Zoning
  property_count: 22
  slug: placestack-com-zoning
jsonld:
- class_count: 120
  name: Placestack Com Context
  property_count: 302
  slug: placestack-com-context
layout: provider
modified: '2026-10-30'
name: placestack-com
nav: Providers
network: true
overview: 'placestack-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Case API, Event API, and 9 more. Tagged areas include Company, Real Estate, Data, Geospatial, and Property.


  The placestack-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  placestack-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 22 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: placestack-com API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: placestack-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.96
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 0.0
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
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/placestack-com/placestack-com-2026-11-03T141253.png
security:
- kind: authentication
  name: placestack-com Authentication
  slug: placestack-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: placestack-com Domain Security
  slug: placestack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: parcel-management
  slug: parcel-management
  url: https://artifacts.apis.io/placestack-com/skills/parcel-management.md
- name: saved-list
  slug: saved-list
  url: https://artifacts.apis.io/placestack-com/skills/saved-list.md
slug: placestack-com
tags:
- Company
- Real Estate
- Data
- Geospatial
- Property
website: https://placestack.com/
---
