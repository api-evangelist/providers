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
    idempotency: documented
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
    pagination_ratio: false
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Receeve Agentic Access
  operation_count: 49
  slug: receeve-agentic-access
  summary_line: 49 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: A formal business arrangement providing for regular dealings or services (such as banking, advertising, or store credit) and involving the establishment and maintenance of an account
  name: Receeve Account API
  slug: receeve-account-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The AccountMandate API from Receeve — 3 operation(s) for accountmandate.
  name: Receeve AccountMandate API
  slug: receeve-accountmandate-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: A claim is an outstanding payment that is owed. You can always update this balance if multiple payments are missed and you want to aggregate the amounts.
  name: Receeve Claim API
  slug: receeve-claim-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The CustomTriggers API from Receeve — 1 operation(s) for customtriggers.
  name: Receeve CustomTriggers API
  slug: receeve-customtriggers-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Debtor API from Receeve — 1 operation(s) for debtor.
  name: Receeve Debtor API
  slug: receeve-debtor-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: Event that happened in Receive systems, for example, claim created or email delivered.
  name: Receeve Event API
  slug: receeve-event-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Files API from Receeve — 1 operation(s) for files.
  name: Receeve Files API
  slug: receeve-files-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Finance Instalments V2 API from Receeve — 5 operation(s) for finance instalments v2.
  name: Receeve Finance Instalments V2 API
  slug: receeve-finance-instalments-v2-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Finance Settlements API from Receeve — 5 operation(s) for finance settlements.
  name: Receeve Finance Settlements API
  slug: receeve-finance-settlements-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: This is the overall strategy to resolve the outstanding payment or debt.
  name: Receeve Journey API
  slug: receeve-journey-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: Communication message in .eml format that was sent to Debtor.
  name: Receeve Message API
  slug: receeve-message-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The PromiseToPay API from Receeve — 1 operation(s) for promisetopay.
  name: Receeve PromiseToPay API
  slug: receeve-promisetopay-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Security API from Receeve — 1 operation(s) for security.
  name: Receeve Security API
  slug: receeve-security-api
- baseURL: https://api.receive-demo.com
  baseurl_source: declared
  description: The Landing Page of the Debtor, used to display, pay the Claims (or other use cases).
  name: Receeve Landing Page API
  slug: receeve-landing-page-api
artifact_total: 36
asyncapis:
- description: Signed outbound webhook event catalog for InDebted's Receive (formerly Receeve) debt servicing platform. Every event is delivered as an HTTP POST with a common envelope and an RSA/SHA-256 signature (b
  name: Receive (Receeve) Webhook Events
  slug: receeve-webhooks-asyncapi
collections:
- collection_type: open
  name: InDebted Receive API Documentation Account API
  slug: open-receeve-account-api
- collection_type: open
  name: InDebted Receive API Documentation Account AccountMandate API
  slug: open-receeve-accountmandate-api
- collection_type: open
  name: InDebted Receive API Documentation Account Claim API
  slug: open-receeve-claim-api
- collection_type: open
  name: InDebted Receive API Documentation Account CustomTriggers API
  slug: open-receeve-customtriggers-api
- collection_type: open
  name: InDebted Receive API Documentation Account Debtor API
  slug: open-receeve-debtor-api
- collection_type: open
  name: InDebted Receive API Documentation Account Event API
  slug: open-receeve-event-api
- collection_type: open
  name: InDebted Receive API Documentation Account Files API
  slug: open-receeve-files-api
- collection_type: open
  name: InDebted Receive API Documentation Account Finance Instalments V2 API
  slug: open-receeve-finance-instalments-v2-api
- collection_type: open
  name: InDebted Receive API Documentation Account Finance Settlements API
  slug: open-receeve-finance-settlements-api
- collection_type: open
  name: InDebted Receive API Documentation Account Journey API
  slug: open-receeve-journey-api
- collection_type: open
  name: InDebted Receive API Documentation Account LandingPage API
  slug: open-receeve-landingpage-api
- collection_type: open
  name: InDebted Receive API Documentation Account Message API
  slug: open-receeve-message-api
- collection_type: open
  name: InDebted Receive API Documentation Account PromiseToPay API
  slug: open-receeve-promisetopay-api
- collection_type: open
  name: InDebted Receive API Documentation Account Security API
  slug: open-receeve-security-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.indebted.co/newsroom
- group: company
  title: ''
  type: Website
  url: https://receeve.com
- group: other
  href: https://artifacts.apis.io/receeve/capabilities/receeve-capability-edges.yml
  title: Receeve Business Capability Map
  type: CapabilityMap
  url: capabilities/receeve-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/receeve/security/receeve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/receeve-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/receeve/agentic-access/receeve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/receeve-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.receeve.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.indebted.co/docs/receive/
- group: docs
  title: ''
  type: APIReference
  url: https://api.receeve.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.indebted.co/docs/receive/integration/tl-dr
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.indebted.co/
- group: auth
  href: https://artifacts.apis.io/receeve/authentication/receeve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/receeve-authentication.yml
- group: docs
  href: https://artifacts.apis.io/receeve/asyncapi/receeve-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/receeve-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/receeve/asyncapi/receeve-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/receeve-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/receeve/mcp/receeve-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/receeve-mcp.yml
- group: agent
  href: https://artifacts.apis.io/receeve/llms/receeve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/receeve-llms.txt
- group: other
  href: https://artifacts.apis.io/receeve/overlays/receeve-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/receeve-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/receeve/conformance/receeve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/receeve-conformance.yml
- group: design
  href: https://artifacts.apis.io/receeve/errors/receeve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/receeve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/receeve/errors/receeve-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/receeve-error-codes.yml
- group: design
  href: https://artifacts.apis.io/receeve/lifecycle/receeve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/receeve-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/receeve/conventions/receeve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/receeve-conventions.yml
- group: design
  href: https://artifacts.apis.io/receeve/conventions/receeve-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/receeve-conventions.yml
- group: design
  href: https://artifacts.apis.io/receeve/data-model/receeve-data-model.yml
  title: ''
  type: DataModel
  url: data-model/receeve-data-model.yml
- group: start
  href: https://artifacts.apis.io/receeve/sandbox/receeve-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/receeve-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/receeve/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Receeve is a no-code debt collection and receivables management SaaS platform, founded in Hamburg, Germany and backed by Speedinvest. It was acquired by InDebted and now operates as the "Receive" product — a debt servicing platform that lets creditors, banks, lenders, utilities and collection agencies automate the full collections lifecycle: importing accounts and claims, running configurable dunning strategies and journeys, sending multi-channel communications (email, SMS, letters, calls), generating hosted debtor landing pages, and reconciling payments, promises-to-pay, instalment plans and settlements. The Receive Client API is an OpenAPI 3.0 REST API secured with OAuth2 client-credentials (Bearer tokens) and emits an extensive catalog of signed webhooks for account, claim, communication, finance, landing-page and strategy events.'
image: https://www.indebted.co/favicon.ico
layout: provider
modified: '2026-10-06'
name: Receeve
nav: Providers
network: true
overview: 'Receeve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, AccountMandate API, Claim API, and 11 more. Tagged areas include Company, Debt Collection, Receivables Management, Debt Servicing, and Collection.


  The Receeve catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Receeve''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, sandbox, and 19 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Receeve API Rules
  rule_count: 61
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 10
  slug: receeve-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/receeve/receeve-2026-09-02T153040.png
security:
- kind: authentication
  name: Receeve Authentication
  slug: receeve-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Receeve Domain Security
  slug: receeve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate to the Receive Client API
  slug: receeve-authenticate
  url: https://artifacts.apis.io/receeve/skills/receeve-authenticate.md
- name: Offer instalments or a settlement and collect payment
  slug: receeve-collect-payment
  url: https://artifacts.apis.io/receeve/skills/receeve-collect-payment.md
- name: Create, track and resolve a collections claim
  slug: receeve-create-and-resolve-claim
  url: https://artifacts.apis.io/receeve/skills/receeve-create-and-resolve-claim.md
slug: receeve
tags:
- Company
- Debt Collection
- Receivables Management
- Debt Servicing
- Collection
- Fintech
- Payments
- Webhook
- Financial Services
- Dunning
website: https://receeve.com
---
