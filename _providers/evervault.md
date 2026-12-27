---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: deployed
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
  score: 35.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.evervault.com
  baseurl_source: declared
  description: The Core API from Evervault — 9 operation(s) for core.
  name: Evervault Core API
  phrasing_intents:
  - id: encrypt
    intent: Encrypt data for a vault app
    question: How do I encrypt a JSON object so it can be stored in a vault app?
  - id: decrypt
    intent: Decrypt data from a vault app
    question: How do I decrypt values that were stored in a vault app?
  - id: fingerprint
    intent: Get a fingerprint of encrypted data
    question: Can I get a fingerprint of encrypted data without seeing the plaintext?
  - id: createFunctionRun
    intent: Run an Evervault Function
    question: How do I invoke an Evervault Function with some data?
  - id: create-client-side-token
    intent: Create a client-side token for a vault action
    question: How do I create a short-lived token that lets a client encrypt data?
  - id: createRelay
    intent: Create a relay for a domain
    question: How do I set up a relay so requests to my domain get forwarded to a destination?
  - id: listRelays
    intent: List all relays for an app
    question: Which relays are configured for my app?
  - id: fetchRelay
    intent: Get a relay by ID
    question: What routes and settings does a specific relay have?
  phrasing_ops: 14
  slug: evervault-core-api
- baseURL: https://api.evervault.com
  baseurl_source: declared
  description: The Payments API from Evervault — 17 operation(s) for payments.
  name: Evervault Payments API
  phrasing_intents:
  - id: createCardInsight
    intent: Check a card's address, name, CVV and phone
    question: Can I verify a cardholder's address and phone with a card insight?
  - id: createBinLookup
    intent: Look up a card's BIN details
    question: What brand and country is a card number from?
  - id: createParLookup
    intent: Look up a card's Payment Account Reference
    question: Is there a stable PAR for a card number that survives reissues?
  - id: createMerchant
    intent: Enroll a merchant with card networks
    question: How do I enroll a new merchant with the card networks?
  - id: listMerchants
    intent: List payment merchants
    question: Which merchants have I enrolled for network tokens?
  - id: getMerchant
    intent: Retrieve a payment merchant
    question: What details are stored for one merchant?
  - id: updateMerchant
    intent: Update a payment merchant
    question: Can I change a merchant's short name or Apple Pay settings?
  - id: deleteMerchant
    intent: Delete a payment merchant
    question: Can I remove a merchant I no longer need?
  phrasing_ops: 42
  slug: evervault-payments-api
- baseURL: https://api.evervault.com
  baseurl_source: declared
  description: The Webhooks API from Evervault — 2 operation(s) for webhooks.
  name: Evervault Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I send events to my own server when data is decrypted?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are set up in my app?
  - id: getWebhookEndpoint
    intent: Retrieve a webhook endpoint
    question: What URL and events does a particular webhook endpoint have?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint's events
    question: Can I change which events a webhook endpoint listens for?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from sending events?
  phrasing_ops: 5
  slug: evervault-webhooks-api
- baseURL: https://api.evervault.com
  baseurl_source: declared
  description: The Evervault API API from Evervault — 0 operation(s) for evervault api.
  name: Evervault API
  slug: evervault-evervault-api-api
artifact_total: 39
asyncapis:
- description: ''
  name: Evervault Webhooks
  slug: evervault-webhooks
collections:
- collection_type: postman
  name: Evervault 3D Secure API
  slug: postman-evervault-3d-secure-api
- collection_type: postman
  name: Evervault Acquirers API
  slug: postman-evervault-acquirers-api
- collection_type: postman
  name: Evervault Card Account Updates API
  slug: postman-evervault-card-account-updates-api
- collection_type: postman
  name: Evervault Client Tokens API
  slug: postman-evervault-client-tokens-api
- collection_type: postman
  name: Evervault Core API
  slug: postman-evervault-core-api
- collection_type: postman
  name: Evervault Functions API
  slug: postman-evervault-functions-api
- collection_type: postman
  name: Evervault Insights API
  slug: postman-evervault-insights-api
- collection_type: postman
  name: Evervault Merchants API
  slug: postman-evervault-merchants-api
- collection_type: postman
  name: Evervault Network Tokens API
  slug: postman-evervault-network-tokens-api
- collection_type: postman
  name: Evervault Payments API
  slug: postman-evervault-payments-api
- collection_type: postman
  name: Evervault Relays API
  slug: postman-evervault-relays-api
- collection_type: postman
  name: Evervault Webhooks API
  slug: postman-evervault-webhooks-api
- collection_type: open
  name: Evervault 3D Secure API
  slug: open-evervault-3d-secure-api
- collection_type: open
  name: Evervault Acquirers API
  slug: open-evervault-acquirers-api
- collection_type: open
  name: Evervault Card Account Updates API
  slug: open-evervault-card-account-updates-api
- collection_type: open
  name: Evervault Client Tokens API
  slug: open-evervault-client-tokens-api
- collection_type: open
  name: Evervault Core API
  slug: open-evervault-core-api
- collection_type: open
  name: Evervault Functions API
  slug: open-evervault-functions-api
- collection_type: open
  name: Evervault Insights API
  slug: open-evervault-insights-api
- collection_type: open
  name: Evervault Merchants API
  slug: open-evervault-merchants-api
- collection_type: open
  name: Evervault Network Tokens API
  slug: open-evervault-network-tokens-api
- collection_type: open
  name: Evervault Payments API
  slug: open-evervault-payments-api
- collection_type: open
  name: Evervault Relays API
  slug: open-evervault-relays-api
- collection_type: open
  name: Evervault Webhooks API
  slug: open-evervault-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/evervault/plans/evervault-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evervault-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/evervault/capabilities/evervault-capability-edges.yml
  title: Evervault Business Capability Map
  type: CapabilityMap
  url: capabilities/evervault-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/evervault/overlays/evervault-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evervault-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/evervault/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evervault.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evervault.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evervault.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evervault.com/core-concepts
- group: company
  title: ''
  type: Blog
  url: https://evervault.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evervault
- group: commercial
  title: ''
  type: Pricing
  url: https://evervault.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.evervault.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evervault.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evervault.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evervault.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://evervault.com/changelog
- group: auth
  href: https://artifacts.apis.io/evervault/authentication/evervault-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evervault-authentication.yml
- group: build
  href: https://artifacts.apis.io/evervault/packages/evervault-packages.yml
  title: ''
  type: Packages
  url: packages/evervault-packages.yml
- group: build
  href: https://artifacts.apis.io/evervault/packages/evervault-packages.yml
  title: ''
  type: SDKs
  url: packages/evervault-packages.yml
- group: build
  href: https://artifacts.apis.io/evervault/cli/evervault-cli.yml
  title: ''
  type: CLI
  url: cli/evervault-cli.yml
- group: design
  href: https://artifacts.apis.io/evervault/components/evervault-components.yml
  title: ''
  type: Components
  url: components/evervault-components.yml
- group: start
  href: https://artifacts.apis.io/evervault/sandbox/evervault-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evervault-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/evervault/mcp/evervault-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evervault-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evervault/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/evervault/llms/evervault-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evervault-llms.txt
- group: agent
  href: https://artifacts.apis.io/evervault/well-known/evervault-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evervault-well-known.yml
- group: auth
  href: https://artifacts.apis.io/evervault/well-known/evervault-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evervault-security.txt
- group: design
  href: https://artifacts.apis.io/evervault/asyncapi/evervault-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/evervault-webhooks.yml
- group: design
  href: https://artifacts.apis.io/evervault/errors/evervault-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evervault-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evervault/conventions/evervault-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evervault-conventions.yml
- group: design
  href: https://artifacts.apis.io/evervault/data-model/evervault-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evervault-data-model.yml
- group: design
  href: https://artifacts.apis.io/evervault/lifecycle/evervault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evervault-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evervault/conformance/evervault-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evervault-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.evervault.com/compliance/pci-compliance
- group: auth
  href: https://artifacts.apis.io/evervault/security/evervault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evervault-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/evervault/security/evervault-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evervault-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://evervault.com/.well-known/security.txt
- group: company
  title: ''
  type: Website
  url: https://evervault.com
- group: commercial
  href: https://artifacts.apis.io/evervault/terms/evervault-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evervault-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evervault/privacy/evervault-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evervault-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evervault/compliance/evervault-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evervault-compliance.yml
- group: other
  href: https://artifacts.apis.io/evervault/eligibility/evervault-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evervault-eligibility.yml
created: '2026-07-17'
description: 'Evervault is a data-security and payments-infrastructure platform that lets developers encrypt, tokenize, and process sensitive data - especially cardholder data - without it touching their own infrastructure. Its model stores encryption keys on Evervault''s side while customers hold the ciphertext, reducing breach scope. Core products include Relay (an encrypting/decrypting proxy), Functions (secure serverless runtimes), Enclaves (AWS Nitro Enclave workloads), UI Components for PCI-compliant card collection, plus payments tooling: network tokens, 3D Secure, BIN lookup, card account updater, and multi-PSP routing. Evervault is PCI DSS Level 1 and SOC 2 Type II, and supports HIPAA and GDPR.'
finops:
- has_sources: true
  method: derived
  name: Evervault Finops
  primary_unit: transaction
  service_category: ''
  slug: evervault-finops
  template: false
image: https://evervault.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: Evervault
nav: Providers
network: true
overview: 'Evervault publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Core API, Payments API, Webhooks API, and 1 more. Tagged areas include Company, Data, Security, Encryption, and Payments.


  The Evervault catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Evervault''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 35 more developer resources.'
plans:
- name: Evervault Plans Pricing
  plan_count: 22
  slug: evervault-plans-pricing
- name: Evervault Price Estimates
  plan_count: 0
  slug: evervault-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Evervault API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 14
  slug: evervault-rules
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 19.5
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.23
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 77.3
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 69.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/evervault/evervault-2026-08-07T165228.png
security:
- kind: authentication
  name: Evervault Authentication
  slug: evervault-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Evervault Domain Security
  slug: evervault-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Evervault Vulnerability Disclosure
  slug: evervault-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Encrypt and decrypt data with Evervault
  slug: evervault-encrypt-decrypt
  url: https://artifacts.apis.io/evervault/skills/evervault-encrypt-decrypt.md
- name: Create and use a network token
  slug: evervault-network-token
  url: https://artifacts.apis.io/evervault/skills/evervault-network-token.md
- name: Configure a Relay and subscribe to webhooks
  slug: evervault-relay-webhooks
  url: https://artifacts.apis.io/evervault/skills/evervault-relay-webhooks.md
slug: evervault
tags:
- Company
- Data
- Security
- Encryption
- Payments
- PCI Compliance
- Tokenization
- Cards
- Developer Tools
website: https://evervault.com
---
