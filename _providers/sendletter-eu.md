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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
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
- acting_count: 8
  human_in_the_loop: 2
  name: SendLetter Agentic Access
  operation_count: 18
  slug: sendletter-eu-agentic-access
  summary_line: 18 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sendletter.eu
  baseurl_source: declared
  description: Checking an address before you send to it.
  name: SendLetter Addresses API
  slug: sendletter-eu-addresses-api
- baseURL: https://sendletter.eu
  baseurl_source: declared
  description: Listing and downloading invoices and full credit notes.
  name: SendLetter Invoices API
  slug: sendletter-eu-invoices-api
- baseURL: https://sendletter.eu
  baseurl_source: declared
  description: Creating, reading, cancelling and downloading letters.
  name: SendLetter Letters API
  slug: sendletter-eu-letters-api
- baseURL: https://sendletter.eu
  baseurl_source: declared
  description: What a letter costs and what a country can be sent.
  name: SendLetter Pricing API
  slug: sendletter-eu-pricing-api
- baseURL: https://sendletter.eu
  baseurl_source: declared
  description: Where status changes are sent, and how to subscribe.
  name: SendLetter Webhooks API
  slug: sendletter-eu-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Sendletter Eu Webhooks
  slug: sendletter-eu-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sendletter-eu/capabilities/sendletter-eu-capability-edges.yml
  title: SendLetter Business Capability Map
  type: CapabilityMap
  url: capabilities/sendletter-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sendletter-eu/agentic-access/sendletter-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendletter-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/rules/sendletter-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/sendletter-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/json-ld/sendletter-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendletter-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendletter-eu/vocabulary/sendletter-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendletter-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendletter-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/asyncapi/sendletter-eu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendletter-eu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/data-model/sendletter-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendletter-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/conventions/sendletter-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendletter-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/conventions/sendletter-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendletter-eu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sendletter-eu/security/sendletter-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sendletter-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/errors/sendletter-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendletter-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendletter-eu/conformance/sendletter-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendletter-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendletter-eu/llms/sendletter-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendletter-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendletter-eu/well-known/sendletter-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sendletter-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/sendletter-eu/well-known/sendletter-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendletter-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendletter-eu/hosts/sendletter-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendletter-eu-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://sendletter.eu/en/support
- group: commercial
  title: ''
  type: Pricing
  url: https://sendletter.eu/en/pricing
- group: start
  title: ''
  type: Login
  url: https://sendletter.eu/en/account/login
- group: auth
  href: https://artifacts.apis.io/sendletter-eu/authentication/sendletter-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendletter-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendletter-eu/security/sendletter-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendletter-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sendletter-eu/security/sendletter-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendletter-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendletter.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://sendletter.eu/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://sendletter.eu/api/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendletter.eu/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendletter.eu/en/privacy
created: '2026-11-24'
description: SendLetter is an online service that allows users to write, print, and post letters without leaving their home. Operating across Europe, it supports multiple languages and offers options such as registered mail, bulk sending, and integration with various platforms. Users can create letters via templates or AI assistance, pay with card or PayPal, and track delivery, with most letters dispatched within one working day.
image: https://sendletter.eu/en/opengraph-image?23f0e043481a7f27
json_schemas:
- name: Address
  property_count: 9
  slug: sendletter-eu-address
- name: Invoice
  property_count: 11
  slug: sendletter-eu-invoice
- name: Letter
  property_count: 19
  slug: sendletter-eu-letter
- name: SavedAddress
  property_count: 6
  slug: sendletter-eu-saved-address
- name: Webhook
  property_count: 6
  slug: sendletter-eu-webhook
jsonld:
- class_count: 7
  name: Sendletter Eu Context
  property_count: 46
  slug: sendletter-eu-context
layout: provider
modified: '2026-11-24'
name: SendLetter
nav: Providers
network: true
overview: 'SendLetter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Addresses API, Invoices API, Letters API, and 2 more. Tagged areas include Company, Online Service, Letter, and Europe.


  The SendLetter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SendLetter''s developer surface includes support, pricing, authentication, documentation, API reference, and 23 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SendLetter API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 3
  slug: sendletter-eu-rules
score:
  band: developing
  composite: 46.1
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
    base: 44.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
security:
- kind: authentication
  name: SendLetter Authentication
  slug: sendletter-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SendLetter Domain Security
  slug: sendletter-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SendLetter Vulnerability Disclosure
  slug: sendletter-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: sendletter-eu-manage-webhooks
  slug: sendletter-eu-manage-webhooks
  url: https://artifacts.apis.io/sendletter-eu/skills/sendletter-eu-manage-webhooks.md
- name: sendletter-eu-prepare-and-send-letter
  slug: sendletter-eu-prepare-and-send-letter
  url: https://artifacts.apis.io/sendletter-eu/skills/sendletter-eu-prepare-and-send-letter.md
- name: sendletter-eu-validate-and-save-address
  slug: sendletter-eu-validate-and-save-address
  url: https://artifacts.apis.io/sendletter-eu/skills/sendletter-eu-validate-and-save-address.md
slug: sendletter-eu
tags:
- Company
- Online Service
- Letter
- Europe
website: https://sendletter.eu/
---
