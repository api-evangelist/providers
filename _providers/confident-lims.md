---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Confident LIMS Agentic Access
  operation_count: 45
  slug: confident-lims-agentic-access
  summary_line: 45 operations · 17 acting
api_count: 3
apis:
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Client organization information
  name: Confident LIMS Client Info API
  phrasing_intents:
  - id: getClient
    intent: Get my client organization information
    question: Which organization am I authenticated as?
  phrasing_ops: 1
  slug: confident-lims-client-info-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Client relationship management
  name: Confident LIMS Clients API
  phrasing_intents:
  - id: getClients
    intent: List clients
    question: Which client organizations are linked to my lab?
  - id: createClient
    intent: Create a client organization
    question: How do I add a new client organization to my lab?
  - id: getClientDetails
    intent: Get a client organization's details
    question: What contact details are on file for a client?
  - id: inviteUserToClient
    intent: Invite a user to a client organization
    question: How do I add a new user to a client organization?
  phrasing_ops: 4
  slug: confident-lims-clients-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Lab organization information
  name: Confident LIMS Lab Info API
  phrasing_intents:
  - id: getLab
    intent: Get my lab's information
    question: What name and contact details are on file for my lab?
  phrasing_ops: 1
  slug: confident-lims-lab-info-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View associated labs
  name: Confident LIMS Labs API
  phrasing_intents:
  - id: getLabs
    intent: List labs
    question: Which labs are associated with my client account?
  - id: getLabDetails
    intent: Get a lab's details
    question: What are the details of a specific lab?
  phrasing_ops: 2
  slug: confident-lims-labs-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Order lifecycle state transitions
  name: Confident LIMS Order Status API
  phrasing_intents:
  - id: verifyOrder
    intent: Start work on an order
    question: How do I move an order from Placed to In Progress?
  - id: completeOrder
    intent: Mark an order as completed
    question: How do I close out an order once testing is done?
  - id: unverifyOrder
    intent: Put an order back to Placed
    question: How do I undo verification on an order?
  - id: reviseOrder
    intent: Reopen a completed order
    question: How do I reopen an order after it was completed?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order that is still in progress?
  - id: uncancelOrder
    intent: Restore a canceled order
    question: How do I undo a canceled order?
  phrasing_ops: 6
  slug: confident-lims-order-status-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View orders and order details
  name: Confident LIMS Orders API
  phrasing_intents:
  - id: getOrders
    intent: List the client's orders
    question: Which orders has my client placed?
  - id: getOrderDetails
    intent: Get a client order's details
    question: What samples are included in a client order?
  - id: getV0LabsOrders
    intent: List orders for a lab
    question: Which orders are pending or in progress at my lab?
  - id: createOrder
    intent: Place a new order
    question: How do I place a new order with samples for a client?
  - id: getV0LabsOrderByOrderId
    intent: Get a lab order's details
    question: What is the status of a lab order?
  - id: editOrder
    intent: Edit a lab order
    question: Can I change the notes on a lab order?
  - id: uploadOrderDocument
    intent: Upload a document for an order
    question: How do I attach a file to an order?
  phrasing_ops: 7
  slug: confident-lims-orders-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Reference data for sample metadata
  name: Confident LIMS Reference Data API
  phrasing_intents:
  - id: getClientSampleTypes
    intent: List sample types for a client
    question: What sample types can a client submit?
  - id: getClientSampleCategories
    intent: List sample categories for a client
    question: What sample categories does a client have?
  - id: getClientSampleProductionMethods
    intent: List sample production methods for a client
    question: What extraction methods can a client submit?
  - id: getClientSampleClassifications
    intent: List sample classifications for a client
    question: What classifications like Indica or Sativa can a client use?
  - id: getCompounds
    intent: List compounds and synonyms
    question: What compound names and synonyms can I use in test results?
  - id: getTestTypes
    intent: List test types for clients
    question: What test types are available to clients?
  - id: getSampleTypes
    intent: List sample types with categories
    question: Which sample types are available and what categories do they belong to?
  - id: getSampleCategories
    intent: List sample categories
    question: What sample categories exist in the system?
  phrasing_ops: 14
  slug: confident-lims-reference-data-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Upload sample images and documents
  name: Confident LIMS Sample Files API
  phrasing_intents:
  - id: uploadSampleImage
    intent: Upload an image for a sample
    question: How do I upload a photo of a sample, like a chromatogram or micro plate?
  - id: uploadSampleCOA
    intent: Upload a Certificate of Analysis PDF
    question: How do I submit the official Certificate of Analysis for a sample?
  - id: uploadSampleCOAAddition
    intent: Upload an additional CoA-related file
    question: Can I upload extra documents that support a Certificate of Analysis?
  phrasing_ops: 3
  slug: confident-lims-sample-files-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: View samples and test results
  name: Confident LIMS Samples API
  phrasing_intents:
  - id: getSamples
    intent: List my client samples
    question: Which samples does my client have in the lab?
  - id: getSampleDetails
    intent: Get a client sample's details
    question: What test results are on a specific client sample?
  - id: getV0LabsSamples
    intent: List lab samples
    question: Which samples are in my lab's inventory?
  - id: getV0LabsSampleBySampleId
    intent: Get a lab sample's details
    question: What are the details of a specific lab sample?
  - id: editSample
    intent: Edit a lab sample's properties
    question: Can I rename a lab sample or change its strain?
  - id: adjustWeightOnHand
    intent: Adjust a lab sample's weight on hand
    question: How do I record that a lab sample was destroyed or used?
  phrasing_ops: 6
  slug: confident-lims-samples-api
- baseURL: https://api.confidentcannabis.com
  baseurl_source: declared
  description: Submit and manage test results
  name: Confident LIMS Test Results API
  phrasing_intents:
  - id: submitTestResults
    intent: Submit test results for a sample
    question: How do I report cannabinoid and terpene results for a cannabis sample?
  phrasing_ops: 1
  slug: confident-lims-test-results-api
arazzos:
- description: A testing client confirms identity, lists recently changed orders, and pulls the finalized sample details for the first order (read-only client credentials).
  name: Confident LIMS — client results sync
  slug: confident-lims-client-results-sync
- description: A lab creates an order for a testing client, verifies it into the workflow, submits test results for a sample, attaches the COA, and completes the order.
  name: Confident LIMS — lab order to finalized results
  slug: confident-lims-lab-order-to-results
artifact_total: 33
asyncapis:
- description: ''
  name: Confident Lims Webhooks
  slug: confident-lims-webhooks
collections:
- collection_type: open
  name: Clients Client Info API
  slug: open-confident-lims-client-info-api
- collection_type: open
  name: Client Info Clients API
  slug: open-confident-lims-clients-api
- collection_type: open
  name: Clients Client Info Lab Info API
  slug: open-confident-lims-lab-info-api
- collection_type: open
  name: Clients Client Info Labs API
  slug: open-confident-lims-labs-api
- collection_type: open
  name: Clients Client Info Order Status API
  slug: open-confident-lims-order-status-api
- collection_type: open
  name: Clients Client Info Orders API
  slug: open-confident-lims-orders-api
- collection_type: open
  name: Clients Client Info Reference Data API
  slug: open-confident-lims-reference-data-api
- collection_type: open
  name: Clients Client Info Sample Files API
  slug: open-confident-lims-sample-files-api
- collection_type: open
  name: Clients Client Info Samples API
  slug: open-confident-lims-samples-api
- collection_type: open
  name: Clients Client Info Test Results API
  slug: open-confident-lims-test-results-api
common:
- group: other
  href: https://artifacts.apis.io/confident-lims/capabilities/confident-lims-capability-edges.yml
  title: Confident LIMS Business Capability Map
  type: CapabilityMap
  url: capabilities/confident-lims-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/confident-lims/plans/confident-lims-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confident-lims-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.confidentlims.com/
- group: other
  href: https://artifacts.apis.io/confident-lims/overlays/confident-lims-clients-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/confident-lims-clients-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/confident-lims/terms/confident-lims-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confident-lims-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confident-lims/privacy/confident-lims-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confident-lims-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confident-lims/eligibility/confident-lims-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confident-lims-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/confident-lims/ai-preferences/confident-lims-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/confident-lims-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/confident-lims/data-license/confident-lims-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/confident-lims-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://confidentlims.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://confidentlims.readme.io/reference
- group: docs
  title: ''
  type: APIReference
  url: https://confidentlims.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.confidentlims.com/products/api
- group: operate
  title: ''
  type: Support
  url: https://help.confidentlims.com/
- group: company
  title: ''
  type: Blog
  url: https://www.confidentlims.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.confidentcannabis.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.confidentlims.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.confidentlims.com/register
- group: start
  title: ''
  type: Login
  url: https://accounts.confidentlims.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.confidentlims.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.confidentlims.com/privacy
- group: auth
  href: https://artifacts.apis.io/confident-lims/conformance/confident-lims-conformance.yml
  title: ''
  type: Compliance
  url: conformance/confident-lims-conformance.yml
- group: auth
  href: https://artifacts.apis.io/confident-lims/authentication/confident-lims-authentication.yml
  title: ''
  type: Authentication
  url: authentication/confident-lims-authentication.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/conventions/confident-lims-conventions.yml
  title: ''
  type: Conventions
  url: conventions/confident-lims-conventions.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/errors/confident-lims-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/confident-lims-problem-types.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/data-model/confident-lims-data-model.yml
  title: ''
  type: DataModel
  url: data-model/confident-lims-data-model.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/lifecycle/confident-lims-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/confident-lims-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/conformance/confident-lims-conformance.yml
  title: ''
  type: Conformance
  url: conformance/confident-lims-conformance.yml
- group: agent
  href: https://artifacts.apis.io/confident-lims/mcp/confident-lims-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/confident-lims-mcp.yml
- group: agent
  href: https://artifacts.apis.io/confident-lims/llms/confident-lims-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confident-lims-llms.txt
- group: design
  href: https://artifacts.apis.io/confident-lims/asyncapi/confident-lims-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/confident-lims-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/confident-lims/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/confident-lims/agentic-access/confident-lims-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/confident-lims-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/confident-lims/security/confident-lims-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confident-lims-domain-security.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/arazzo/confident-lims-lab-order-to-results.yml
  title: Lab order to finalized results
  type: Arazzo
  url: arazzo/confident-lims-lab-order-to-results.yml
- group: design
  href: https://artifacts.apis.io/confident-lims/arazzo/confident-lims-client-results-sync.yml
  title: Client results sync
  type: Arazzo
  url: arazzo/confident-lims-client-results-sync.yml
created: '2026-07-17'
description: Confident LIMS (CC Software LLC, formerly Confident Cannabis, founded 2015) is a cloud-based Laboratory Information Management System for high-velocity analytical testing labs and their testing clients. It manages samples from accession through workflow, results, and reporting, automates regulatory compliance (ISO 17025, TNI/NELAP, SOC 2, FDA 21 CFR Part 11), and gives clients a self-service ordering and results portal. It serves cannabis, food & beverage, agriculture, nutraceuticals, cosmetics, environmental, industrial chemicals, and oil & gas labs. The Confident Cannabis REST API (v0, api.confidentcannabis.com) exposes labs, clients, and shared reference data with API-key + HMAC-SHA256 request signing and result webhooks.
finops:
- has_sources: true
  method: derived
  name: Confident LIMS Finops
  primary_unit: tier fee / month
  service_category: ''
  slug: confident-lims-finops
  template: false
image: https://files.readme.io/ebcaf628c1535f1f7354303ab5d660f8ee74c181042849f2f2954f5c025a3e1d-Brand_Symbol.svg
layout: provider
modified: '2026-07-18'
name: Confident LIMS
nav: Providers
network: true
overview: 'Confident LIMS publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Client Info API, Clients API, Lab Info API, and 7 more. Tagged areas include Company, LIMS, Laboratory Information Management, Analytical Testing, and Cannabis Testing.


  The Confident LIMS catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Confident LIMS''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Confident LIMS Plans Pricing
  plan_count: 24
  slug: confident-lims-plans-pricing
- name: Confident LIMS Price Estimates
  plan_count: 0
  slug: confident-lims-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Confident LIMS API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 2
  slug: confident-lims-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.64
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 32.0
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/confident-lims/confident-lims-2026-07-25T210248.png
security:
- kind: authentication
  name: Confident LIMS Authentication
  slug: confident-lims-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Confident LIMS Domain Security
  slug: confident-lims-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Onboard a testing client and create an order
  slug: confident-lims-create-order
  url: https://artifacts.apis.io/confident-lims/skills/confident-lims-create-order.md
- name: Retrieve your orders, samples, and results as a testing client
  slug: confident-lims-retrieve-client-results
  url: https://artifacts.apis.io/confident-lims/skills/confident-lims-retrieve-client-results.md
- name: Submit lab test results for a sample
  slug: confident-lims-submit-test-results
  url: https://artifacts.apis.io/confident-lims/skills/confident-lims-submit-test-results.md
slug: confident-lims
tags:
- Company
- LIMS
- Laboratory Information Management
- Analytical Testing
- Cannabis Testing
- Compliance
- Sample Management
- Lab Software
website: https://www.confidentlims.com/
---
