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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: partial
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Peppyrus Agentic Access
  operation_count: 12
  slug: peppyrus-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- description: Peppyrus API provides access to Peppol e‑invoicing services via a free and paid plan.
  name: Peppyrus API
  slug: peppyrus-api
- baseURL: https://api.peppyrus.be/v1
  baseurl_source: declared
  description: Operations on messages
  name: Peppyrus Message API
  phrasing_intents:
  - id: postMessage
    intent: Send a PEPPOL document
    question: How do I send an e-invoice to a PEPPOL partner?
  - id: getMessageList
    intent: List sent or received messages
    question: Which messages have I sent or received?
  - id: getMessageById
    intent: Get a message and its content
    question: What does a specific message contain?
  - id: deleteMessageById
    intent: Delete a message
    question: How do I delete a message I sent by mistake?
  - id: patchMessageByIdConfirm
    intent: Confirm a message was received
    question: How do I confirm I received a PEPPOL message?
  - id: getMessageByIdRender
    intent: Render a message as PDF or HTML
    question: Can I view an invoice as a PDF?
  - id: getMessageByIdReport
    intent: Get the delivery report for a message
    question: Did my message get delivered?
  phrasing_ops: 7
  slug: peppyrus-message-api
- baseURL: https://api.peppyrus.be/v1
  baseurl_source: declared
  description: Information linked to the organization
  name: Peppyrus Organization API
  phrasing_intents:
  - id: getOrganizationInfo
    intent: Get my organization's general info
    question: What is my organization's name and details in Peppyrus?
  - id: getOrganizationPeppol
    intent: Get my organization's PEPPOL info
    question: What is my organization's PEPPOL BIS Party Identifier and name?
  phrasing_ops: 2
  slug: peppyrus-organization-api
- baseURL: https://api.peppyrus.be/v1
  baseurl_source: declared
  description: Lookup operations
  name: Peppyrus Peppol API
  phrasing_intents:
  - id: getPeppolBestMatch
    intent: Find the best Peppol participant for a VAT number
    question: Which Peppol participant ID matches a VAT number in a country?
  - id: getPeppolLookup
    intent: Look up a participant's SMP capabilities
    question: What can a participant do, as advertised in its SMP?
  - id: getPeppolSearch
    intent: Search the Peppol directory
    question: How do I find a Peppol participant by name or country?
  phrasing_ops: 3
  slug: peppyrus-peppol-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/peppyrus/capabilities/peppyrus-capability-edges.yml
  title: Peppyrus Business Capability Map
  type: CapabilityMap
  url: capabilities/peppyrus-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/peppyrus/conformance/peppyrus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peppyrus-conformance.yml
- group: other
  href: https://artifacts.apis.io/peppyrus/overlays/peppyrus-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peppyrus-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/peppyrus/hosts/peppyrus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peppyrus-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://customer.peppyrus.be/register?language=en
- group: auth
  href: https://artifacts.apis.io/peppyrus/security/peppyrus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppyrus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peppyrus.be/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peppyrus.be/en
- group: docs
  title: ''
  type: Documentation
  url: https://api.peppyrus.be/v1/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.peppyrus.be/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://peppyrus.be/en#get-started
- group: operate
  title: ''
  type: Support
  url: https://customer.peppyrus.be/login?language=en
created: '2026-10-27'
description: Peppyrus provides a free Peppol Access Point, enabling businesses to connect to the global e‑invoicing network. It offers both a test environment (https://api.test.peppyrus.be/v1) and a production API (https://api.peppyrus.be/v1) for seamless integration, along with a customer portal for managing invoices and licenses. The service is certified, developer‑friendly, and includes free and paid plans.
json_schemas:
- name: MessageBody
  property_count: 5
  slug: peppyrus-message-body
- name: Message Render
  property_count: 2
  slug: peppyrus-message-render
- name: Message Report
  property_count: 2
  slug: peppyrus-message-report
- name: Message
  property_count: 10
  slug: peppyrus-message
- name: OrganizationInfo
  property_count: 7
  slug: peppyrus-organization-info
- name: Participant
  property_count: 3
  slug: peppyrus-participant
jsonld:
- class_count: 18
  name: Peppyrus Context
  property_count: 54
  slug: peppyrus-context
layout: provider
modified: '2026-10-27'
name: Peppyrus
nav: Providers
network: true
overview: 'Peppyrus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Message API, Organization API, Peppol API, and 1 more. Tagged areas include Company, Peppol, E-Invoicing, and Free.


  The Peppyrus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peppyrus'' developer surface includes signup flow, documentation, API reference, getting-started guide, support, and 7 more developer resources.'
plans:
- name: Peppyrus Plans Pricing
  plan_count: 0
  slug: peppyrus-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Peppyrus Rate Limits
  slug: peppyrus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Peppyrus API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: peppyrus-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 28
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 58.1
    developer_ergonomics: 41.9
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peppyrus/peppyrus-2026-11-03T141129.png
security:
- kind: authentication
  name: Peppyrus Authentication
  slug: peppyrus-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peppyrus Domain Security
  slug: peppyrus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peppyrus
tags:
- Company
- Peppol
- E-Invoicing
- Free
website: https://peppyrus.be/
---
