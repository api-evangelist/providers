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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Ansa Agentic Access
  operation_count: 53
  slug: ansa-agentic-access
  summary_line: 53 operations · 33 acting
api_count: 1
apis:
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Add Incentive API from Ansa — 1 operation(s) for add incentive.
  name: Ansa Add Incentive API
  slug: ansa-add-incentive-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Customer Segments API from Ansa — 3 operation(s) for customer segments.
  name: Ansa Customer Segments API
  slug: ansa-customer-segments-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Customers API from Ansa — 19 operation(s) for customers.
  name: Ansa Customers API
  slug: ansa-customers-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Initialize Payment Session API from Ansa — 1 operation(s) for initialize payment session.
  name: Ansa Initialize Payment Session API
  slug: ansa-initialize-payment-session-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Merchants API from Ansa — 10 operation(s) for merchants.
  name: Ansa Merchants API
  slug: ansa-merchants-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Refunds API from Ansa — 3 operation(s) for refunds.
  name: Ansa Refunds API
  slug: ansa-refunds-api
- baseURL: https://api.getansa.com
  baseurl_source: declared
  description: The Transactions API from Ansa — 3 operation(s) for transactions.
  name: Ansa Transactions API
  slug: ansa-transactions-api
artifact_total: 24
asyncapis:
- description: ''
  name: Ansa Webhooks
  slug: ansa-webhooks
collections:
- collection_type: open
  name: Ansa Add Incentive API
  slug: open-ansa-add-incentive-api
- collection_type: open
  name: Ansa Add Incentive Customer Segments API
  slug: open-ansa-customer-segments-api
- collection_type: open
  name: Ansa Add Incentive Customers API
  slug: open-ansa-customers-api
- collection_type: open
  name: Ansa Add Incentive Initialize Payment Session API
  slug: open-ansa-initialize-payment-session-api
- collection_type: open
  name: Ansa Add Incentive Merchants API
  slug: open-ansa-merchants-api
- collection_type: open
  name: Ansa Add Incentive Refunds API
  slug: open-ansa-refunds-api
- collection_type: open
  name: Ansa Add Incentive Transactions API
  slug: open-ansa-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/ansa/capabilities/ansa-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ansa-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ansa.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ansa.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ansa.dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ansa.dev/docs/get-started-with-ansa
- group: company
  title: ''
  type: Blog
  url: https://www.ansa.dev/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@getansa.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetAnsa
- group: start
  title: ''
  type: Login
  url: https://portal.getansa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ansa.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ansa.dev/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getansa.com/
- group: auth
  href: https://artifacts.apis.io/ansa/authentication/ansa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ansa-authentication.yml
- group: design
  href: https://artifacts.apis.io/ansa/conventions/ansa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ansa-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansa/conventions/ansa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ansa-conventions.yml
- group: design
  href: https://artifacts.apis.io/ansa/errors/ansa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ansa-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ansa/errors/ansa-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/ansa-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/ansa/sandbox/ansa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ansa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ansa/lifecycle/ansa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ansa-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ansa/packages/ansa-packages.yml
  title: ''
  type: Packages
  url: packages/ansa-packages.yml
- group: build
  href: https://artifacts.apis.io/ansa/packages/ansa-packages.yml
  title: ''
  type: SDKs
  url: packages/ansa-packages.yml
- group: agent
  href: https://artifacts.apis.io/ansa/mcp/ansa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ansa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ansa/llms/ansa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ansa-llms.txt
- group: other
  href: https://artifacts.apis.io/ansa/overlays/ansa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ansa-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ansa/conformance/ansa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ansa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-trust-center.yml
  title: ''
  type: Compliance
  url: security/ansa-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ansa/asyncapi/ansa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ansa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ansa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ansa/data-model/ansa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ansa-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ansa/agentic-access/ansa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ansa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ansa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ansa/security/ansa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ansa.dev/
- group: commercial
  href: https://artifacts.apis.io/ansa/terms/ansa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansa/privacy/ansa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ansa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ansa/eligibility/ansa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ansa/data-license/ansa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansa-data-license.yml
created: '2026-07-17'
description: Ansa is a stored-value platform that lets businesses launch branded digital wallets — closed-loop balances, incentives, and loyalty — to turn payments into a revenue and retention driver. Its REST API and mobile SDKs (AnsaCore and AnsaUI for iOS, Android, and React Native) cover customers, payment methods, wallet funding, transactions, refunds, customer segments, incentive campaigns, promotional accounts, virtual cards, settlements, and webhooks. Authentication is via environment-scoped API keys with idempotency and cursor pagination. Ansa is backed by Bain Capital Ventures and targets marketplaces, platform businesses, and quick-service restaurants.
image: https://cdn.prod.website-files.com/64de31babb6dd82d228e90ab/66281fc1b9e68f64aa95a0e3_meta_image_ansa_home.png
layout: provider
modified: '2026-07-17'
name: Ansa
nav: Providers
network: true
overview: 'Ansa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Add Incentive API, Customer Segments API, Customers API, and 4 more. Tagged areas include Company, Fintech, Payments, Stored Value, and Digital Wallet.


  The Ansa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ansa''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 30 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Ansa API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: ansa-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 19.5
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.44
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ansa/ansa-2026-07-25T200309.png
security:
- kind: authentication
  name: Ansa Authentication
  slug: ansa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ansa Domain Security
  slug: ansa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ansa Trust Center
  slug: ansa-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Accept a wallet payment
  slug: ansa-accept-payment
- name: Onboard a customer and fund their wallet
  slug: ansa-onboard-and-fund-wallet
- name: Refund a transaction
  slug: ansa-refund-transaction
- name: Run an incentive campaign
  slug: ansa-run-incentive-campaign
slug: ansa
tags:
- Company
- Fintech
- Payments
- Stored Value
- Digital Wallet
- Loyalty
- Incentives
- Loyalty & Incentives
website: https://www.ansa.dev/
---
