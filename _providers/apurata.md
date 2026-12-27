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
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://apurata.com
  baseurl_source: spec
  description: Financing configuration and limits
  name: Apurata Config API
  slug: apurata-config-api
- baseURL: https://apurata.com
  baseurl_source: spec
  description: Order lifecycle (create, read, confirm, cancel)
  name: Apurata Orders API
  slug: apurata-orders-api
- baseURL: https://apurata.com
  baseurl_source: spec
  description: Total and partial refunds
  name: Apurata Refunds API
  slug: apurata-refunds-api
- baseURL: https://apurata.com
  baseurl_source: spec
  description: Embeddable checkout widgets (HTML)
  name: Apurata Widgets API
  slug: apurata-widgets-api
artifact_total: 16
asyncapis:
- description: Outbound webhook events Apurata delivers to a merchant-registered URL as an aCuotaz installment order moves through its lifecycle. Generated from the public webhook documentation at docs.apurata.com/P
  name: Apurata aCuotaz Order Webhooks
  slug: apurata-acuotaz-asyncapi
- description: ''
  name: Apurata Acuotaz Webhooks
  slug: apurata-acuotaz-webhooks
collections:
- collection_type: open
  name: Apurata aCuotaz POS REST config API
  slug: open-apurata-config-api
- collection_type: open
  name: Apurata aCuotaz POS REST config orders API
  slug: open-apurata-orders-api
- collection_type: open
  name: Apurata aCuotaz POS REST config refunds API
  slug: open-apurata-refunds-api
- collection_type: open
  name: Apurata aCuotaz POS REST config widgets API
  slug: open-apurata-widgets-api
common:
- group: company
  title: ''
  type: Website
  url: https://apurata.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apurata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apurata.com/POS/intro/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apurata.com/POS/rest_api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apurata.com/POS/intro/
- group: operate
  title: ''
  type: Support
  url: https://apurata.com/blog/contacto/
- group: company
  title: ''
  type: Blog
  url: https://apurata.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apurata
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apurata.com/blog/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apurata.com/blog/privacidad/
- group: start
  title: ''
  type: SignUp
  url: https://apurata.com/app/
- group: build
  href: https://artifacts.apis.io/apurata/packages/apurata-packages.yml
  title: ''
  type: Packages
  url: packages/apurata-packages.yml
- group: build
  href: https://artifacts.apis.io/apurata/packages/apurata-packages.yml
  title: ''
  type: SDKs
  url: packages/apurata-packages.yml
- group: design
  href: https://artifacts.apis.io/apurata/components/apurata-components.yml
  title: ''
  type: Components
  url: components/apurata-components.yml
- group: agent
  href: https://artifacts.apis.io/apurata/well-known/apurata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apurata-well-known.yml
- group: auth
  href: https://artifacts.apis.io/apurata/well-known/apurata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apurata-security.txt
- group: agent
  href: https://artifacts.apis.io/apurata/mcp/apurata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/apurata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apurata/llms/apurata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apurata-llms.txt
- group: other
  href: https://artifacts.apis.io/apurata/overlays/apurata-acuotaz-pos-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apurata-acuotaz-pos-overlay.yaml
- group: design
  href: https://artifacts.apis.io/apurata/conformance/apurata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apurata-conformance.yml
- group: design
  href: https://artifacts.apis.io/apurata/errors/apurata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apurata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apurata/lifecycle/apurata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apurata-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/apurata/authentication/apurata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apurata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apurata/security/apurata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apurata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apurata/security/apurata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apurata-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://apurata.com/.well-known/vdp.txt
- group: start
  href: https://artifacts.apis.io/apurata/sandbox/apurata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apurata-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apurata/conventions/apurata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apurata-conventions.yml
- group: design
  href: https://artifacts.apis.io/apurata/conventions/apurata-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apurata-conventions.yml
- group: design
  href: https://artifacts.apis.io/apurata/data-model/apurata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apurata-data-model.yml
- group: design
  href: https://artifacts.apis.io/apurata/asyncapi/apurata-acuotaz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apurata-acuotaz-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/apurata/asyncapi/apurata-acuotaz-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/apurata-acuotaz-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/apurata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/apurata/terms/apurata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apurata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apurata/privacy/apurata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apurata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apurata/eligibility/apurata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apurata-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apurata/data-license/apurata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apurata-data-license.yml
created: '2026-07-17'
description: Apurata (legal name Tecno Creditos S.A.C.) is a Peruvian financial-technology company, authorized by Peru's banking regulator (SBS), that provides fast fully online personal loans and the aCuotaz "buy now, pay later" installment-financing product for e-commerce merchants. Consumers borrow from S/100 to S/1,000 with funding in as little as 29 minutes, repaid across 1-8 installments. For merchants, aCuotaz adds installment checkout with 0% interest options, pays the merchant upfront, and integrates via a REST API, webhooks, and prebuilt payment-gateway plugins for WooCommerce, Magento 2, Shopify, VTEX, Salesforce, OpenCart, and PrestaShop. Apurata also operates aPagos and a Samsung Finance+ financing API.
image: https://apurata.com/app/logo512.png
layout: provider
modified: '2026-07-18'
name: Apurata
nav: Providers
network: true
overview: 'Apurata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Config API, Orders API, Refunds API, and 1 more. Tagged areas include Company, Financial Services, Fintech, Lending, and Buy Now Pay Later.


  The Apurata catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Apurata''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Apurata API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 2
  slug: apurata-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.67
  coverage:
    artifact_dirs: 30
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 21.7
    developer_ergonomics: 71.5
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apurata/apurata-2026-07-25T200944.png
security:
- kind: authentication
  name: Apurata Authentication
  slug: apurata-authentication
  summary_line: http/apiKey · 4 schemes
- kind: domain-security
  name: Apurata Domain Security
  slug: apurata-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Apurata Vulnerability Disclosure
  slug: apurata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Create and confirm an aCuotaz installment order
  slug: apurata-create-and-confirm-order
  url: https://artifacts.apis.io/apurata/skills/apurata-create-and-confirm-order.md
- name: Refund an aCuotaz order
  slug: apurata-refund-order
  url: https://artifacts.apis.io/apurata/skills/apurata-refund-order.md
slug: apurata
tags:
- Company
- Financial Services
- Fintech
- Lending
- Buy Now Pay Later
- Installment Payments
- Consumer Credit
- Payments
- E-Commerce
- Peru
- Latin America
website: https://apurata.com
---
