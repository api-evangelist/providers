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
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Fave Agentic Access
  operation_count: 6
  slug: fave-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://omni.myfave.com
  baseurl_source: declared
  description: Create charges via QR code or merchant scan.
  name: Fave Payments API
  slug: fave-payments-api
- baseURL: https://omni.myfave.com
  baseurl_source: declared
  description: Look up, list, acknowledge and refund transactions.
  name: Fave Transactions API
  slug: fave-transactions-api
arazzos:
- description: Create a QR-code charge, confirm it succeeded via transaction lookup, then issue a full refund. All operationIds are verified against the FavePay Omni OpenAPI.
  name: Accept a FavePay Omni payment and refund it
  slug: fave-accept-and-refund
- description: Charge a customer via merchant scan, then list the outlet's recent transactions and acknowledge the new one. All operationIds are verified against the FavePay Omni OpenAPI.
  name: Merchant-scan charge and reconcile
  slug: fave-scan-and-reconcile
artifact_total: 15
asyncapis:
- description: Webhook (callback) event surface for FavePay Omni. Fave POSTs the transaction object to the partner's callback_url whenever a transaction changes status. Each payload carries a `sign` (HMAC-SHA256) fi
  name: FavePay Omni Webhooks
  slug: fave-favepay-omni-asyncapi
- description: ''
  name: Fave Favepay Omni Webhooks
  slug: fave-favepay-omni-webhooks
collections:
- collection_type: open
  name: FavePay Omni (FPO) Payments API
  slug: open-fave-payments-api
- collection_type: open
  name: FavePay Omni (FPO) Payments Transactions API
  slug: open-fave-transactions-api
common:
- group: company
  title: ''
  type: Website
  url: https://myfave.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.myfave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.myfave.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.myfave.com/fpo-guide.html
- group: operate
  title: ''
  type: Support
  url: https://help.myfave.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.favebiz.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.favebiz.com/sign-up?ref=favebiz
- group: start
  title: ''
  type: Login
  url: https://app.favebiz.com/?ref=favebiz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.myfave.com/hc/en-us/sections/205050988-Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.myfave.com/hc/en-us/sections/205051008-Privacy-Policy
- group: auth
  href: https://artifacts.apis.io/fave/authentication/fave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fave-authentication.yml
- group: docs
  href: https://artifacts.apis.io/fave/openapi/_original/fave-favepay-omni-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/fave-favepay-omni-openapi.yml
- group: docs
  href: https://artifacts.apis.io/fave/asyncapi/fave-favepay-omni-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/fave-favepay-omni-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/fave/asyncapi/fave-favepay-omni-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fave-favepay-omni-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fave/conventions/fave-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fave-conventions.yml
- group: design
  href: https://artifacts.apis.io/fave/errors/fave-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fave-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fave/lifecycle/fave-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fave-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/fave/sandbox/fave-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fave-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fave/conformance/fave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fave-conformance.yml
- group: design
  href: https://artifacts.apis.io/fave/data-model/fave-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fave-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fave/mcp/fave-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fave-mcp.yml
- group: other
  href: https://artifacts.apis.io/fave/overlays/fave-favepay-omni-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fave-favepay-omni-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fave/llms/fave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fave-llms.txt
- group: design
  href: https://artifacts.apis.io/fave/arazzo/fave-accept-and-refund.yml
  title: Accept a FavePay Omni payment and refund it
  type: Arazzo
  url: arazzo/fave-accept-and-refund.yml
- group: design
  href: https://artifacts.apis.io/fave/arazzo/fave-scan-and-reconcile.yml
  title: Merchant-scan charge and reconcile
  type: Arazzo
  url: arazzo/fave-scan-and-reconcile.yml
- group: agent
  href: https://artifacts.apis.io/fave/agentic-access/fave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fave/security/fave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fave-domain-security.yml
created: '2026-07-17'
description: 'Fave is a Malaysia- and Singapore-based lifestyle and payments app offering deals, cashback, rewards, eCards, and QR-code payments, operated by Fave Asia Technologies and owned by Pine Labs. For merchants and platforms, Fave exposes the FavePay Omni (FPO) partner API: create single-use QR codes or payment URLs, process customer-presented (merchant-scan) charges, look up, list, and acknowledge transactions, issue full or partial refunds, and receive signed webhook callbacks on every status change. Every request is signed with HMAC-SHA256 using a secret key Fave issues during partner onboarding. FavePay Omni operates across Malaysia (MY), Singapore (SG), and Indonesia (ID).'
image: https://myfave.com/banner.png
layout: provider
modified: '2026-07-19'
name: Fave
nav: Providers
network: true
overview: 'Fave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Payments API and Transactions API. Tagged areas include Company, Payments, Fintech, QR Payments, and Loyalty.


  The Fave catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Fave''s developer surface includes documentation, API reference, support, engineering blog, signup flow, authentication, sandbox, and 21 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Fave API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: fave-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 22.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fave/fave-2026-07-25T214253.png
security:
- kind: authentication
  name: Fave Authentication
  slug: fave-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fave Domain Security
  slug: fave-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Accept a FavePay Omni QR payment
  slug: fave-accept-qr-payment
  url: https://artifacts.apis.io/fave/skills/fave-accept-qr-payment.md
- name: Charge via merchant scan
  slug: fave-merchant-scan-charge
  url: https://artifacts.apis.io/fave/skills/fave-merchant-scan-charge.md
- name: Refund and reconcile transactions
  slug: fave-refund-and-reconcile
  url: https://artifacts.apis.io/fave/skills/fave-refund-and-reconcile.md
slug: fave
tags:
- Company
- Payments
- Fintech
- QR Payments
- Loyalty
- Cashback
- Merchant Services
- Southeast Asia
- Webhook
website: https://myfave.com
---
