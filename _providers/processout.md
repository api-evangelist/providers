---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: ProcessOut Agentic Access
  operation_count: 27
  slug: processout-agentic-access
  summary_line: 27 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Balances API from ProcessOut — 1 operation(s) for balances.
  name: ProcessOut Balances API
  slug: processout-balances-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Cards API from ProcessOut — 2 operation(s) for cards.
  name: ProcessOut Cards API
  slug: processout-cards-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Customers API from ProcessOut — 3 operation(s) for customers.
  name: ProcessOut Customers API
  slug: processout-customers-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Events API from ProcessOut — 1 operation(s) for events.
  name: ProcessOut Events API
  slug: processout-events-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Invoices API from ProcessOut — 6 operation(s) for invoices.
  name: ProcessOut Invoices API
  slug: processout-invoices-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Network Tokens API from ProcessOut — 1 operation(s) for network tokens.
  name: ProcessOut Network Tokens API
  slug: processout-network-tokens-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Payouts API from ProcessOut — 3 operation(s) for payouts.
  name: ProcessOut Payouts API
  slug: processout-payouts-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Projects API from ProcessOut — 1 operation(s) for projects.
  name: ProcessOut Projects API
  slug: processout-projects-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Transactions API from ProcessOut — 1 operation(s) for transactions.
  name: ProcessOut Transactions API
  slug: processout-transactions-api
- baseURL: https://api.processout.com
  baseurl_source: declared
  description: The Uploads API from ProcessOut — 3 operation(s) for uploads.
  name: ProcessOut Uploads API
  slug: processout-uploads-api
artifact_total: 32
asyncapis:
- description: ''
  name: Processout Webhooks
  slug: processout-webhooks
collections:
- collection_type: open
  name: ProcessOut Balances API
  slug: open-processout-balances-api
- collection_type: open
  name: ProcessOut Balances Cards API
  slug: open-processout-cards-api
- collection_type: open
  name: ProcessOut Balances Customers API
  slug: open-processout-customers-api
- collection_type: open
  name: ProcessOut Balances Events API
  slug: open-processout-events-api
- collection_type: open
  name: ProcessOut Balances Invoices API
  slug: open-processout-invoices-api
- collection_type: open
  name: ProcessOut Balances Network Tokens API
  slug: open-processout-network-tokens-api
- collection_type: open
  name: ProcessOut Balances Payouts API
  slug: open-processout-payouts-api
- collection_type: open
  name: ProcessOut Balances Projects API
  slug: open-processout-projects-api
- collection_type: open
  name: ProcessOut Balances Transactions API
  slug: open-processout-transactions-api
- collection_type: open
  name: ProcessOut Balances Uploads API
  slug: open-processout-uploads-api
common:
- group: other
  href: https://artifacts.apis.io/processout/capabilities/processout-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/processout-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/processout/rate-limits/processout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/processout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/processout/terms/processout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/processout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/processout/privacy/processout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/processout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/processout/compliance/processout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/processout-compliance.yml
- group: other
  href: https://artifacts.apis.io/processout/eligibility/processout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/processout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/processout/ai-preferences/processout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/processout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/processout/data-license/processout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/processout-data-license.yml
- group: docs
  href: https://artifacts.apis.io/processout/openapi/_original/processout-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/processout-openapi.json
- group: other
  href: https://artifacts.apis.io/processout/overlays/processout-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/processout-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/processout/mcp/processout-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/processout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/processout/llms/processout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/processout-llms.txt
- group: agent
  href: https://artifacts.apis.io/processout/agentic-access/processout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/processout-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/processout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/processout/packages/processout-packages.yml
  title: ''
  type: Packages
  url: packages/processout-packages.yml
- group: build
  href: https://artifacts.apis.io/processout/packages/processout-packages.yml
  title: ''
  type: SDKs
  url: packages/processout-packages.yml
- group: design
  href: https://artifacts.apis.io/processout/components/processout-components.yml
  title: ''
  type: Components
  url: components/processout-components.yml
- group: auth
  href: https://artifacts.apis.io/processout/authentication/processout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/processout-authentication.yml
- group: design
  href: https://artifacts.apis.io/processout/conventions/processout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/processout-conventions.yml
- group: design
  href: https://artifacts.apis.io/processout/conventions/processout-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/processout-conventions.yml
- group: operate
  href: https://artifacts.apis.io/processout/rate-limits/processout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/processout-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/processout/errors/processout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/processout-problem-types.yml
- group: build
  href: https://artifacts.apis.io/processout/errors/processout-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/processout-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/processout/data-model/processout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/processout-data-model.yml
- group: start
  href: https://artifacts.apis.io/processout/sandbox/processout-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/processout-sandbox.yml
- group: design
  href: https://artifacts.apis.io/processout/lifecycle/processout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/processout-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/processout/conformance/processout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/processout-conformance.yml
- group: design
  href: https://artifacts.apis.io/processout/asyncapi/processout-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/processout-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/processout/security/processout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/processout-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.processout.com/security
- group: auth
  href: https://artifacts.apis.io/processout/security/processout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/processout-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.processout.com/security
- group: agent
  href: https://artifacts.apis.io/processout/well-known/processout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/processout-well-known.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.processout.com/
- group: company
  title: ''
  type: Website
  url: https://www.processout.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.processout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.processout.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.processout.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.processout.com/docs/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://github.com/processout
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/processout
- group: operate
  title: ''
  type: Support
  url: https://docs.processout.com/docs/faq
- group: company
  title: ''
  type: Blog
  url: https://www.processout.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.processout.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.processout.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.processout.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/processout/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/processout
created: '2026-07-17'
description: ProcessOut is a payments technical layer and orchestration platform that standardizes how merchants connect to 100+ payment providers (PSPs and alternative payment methods). It provides a PCI DSS card vault, tokenization for recurring and one-click payments, dynamic no-code checkout, ML-based smart routing to lift authorization rates and cut cost, plus analytics and transaction reconciliation. The REST API (https://api.processout.com) authenticates with HTTP Basic project keys, supports idempotency keys and webhooks, and ships first-party SDKs for Node.js, Python, Ruby, PHP and Go plus client-side ProcessOut.js and iOS/Android. A hosted MCP server exposes the API and docs to AI agents. Originally a Techstars company, ProcessOut is now part of Checkout.com.
image: https://cdn.prod.website-files.com/65688bb5be2a2261a634aa71/65d8bb4c124d1591e814f499_o%20grid.jpg
layout: provider
mcp_servers:
- description: ProcessOut publishes an official, hosted (remote) Model Context Protocol server that gives AI code editors (Cursor, Windsurf) and assistants (Claude Desktop) direct access to the ProcessOut API and do
  name: ProcessOut MCP Server
  slug: processout
modified: '2026-07-20'
name: ProcessOut
nav: Providers
network: true
overview: 'ProcessOut publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Balances API, Cards API, Customers API, and 7 more. Tagged areas include Payments, Payment Orchestration, Smart Routing, Tokenization, and Checkout.


  The ProcessOut catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ProcessOut''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 41 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 1
  name: ProcessOut Rate Limits
  slug: processout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ProcessOut API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 6
  slug: processout-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 19.5
      score: 44.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 60.1
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/processout/processout-2026-08-17T081342.png
security:
- kind: authentication
  name: ProcessOut Authentication
  slug: processout-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProcessOut Domain Security
  slug: processout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ProcessOut Vulnerability Disclosure
  slug: processout-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: Accept a card payment
  slug: processout-accept-card-payment
- name: Handle a webhook event
  slug: processout-handle-webhook-event
- name: Reconcile payouts and reports
  slug: processout-reconcile-payouts
- name: Save a token and charge for future payments
  slug: processout-save-token-and-charge
slug: processout
tags:
- Payments
- Payment Orchestration
- Smart Routing
- Tokenization
- Checkout
- Reconciliation
- Fraud Prevention
- 3D Secure
- Company
website: https://www.processout.com/
---
