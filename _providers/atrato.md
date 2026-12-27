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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Atrato Agentic Access
  operation_count: 13
  slug: atrato-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api-sandbox.atratopago.com
  baseurl_source: declared
  description: The Ecommerce API from Atrato — 7 operation(s) for ecommerce.
  name: Atrato Ecommerce API
  slug: atrato-ecommerce-api
- baseURL: https://api-sandbox.atratopago.com
  baseurl_source: declared
  description: The Integration API from Atrato — 6 operation(s) for integration.
  name: Atrato Integration API
  slug: atrato-integration-api
artifact_total: 11
asyncapis:
- description: ''
  name: Atrato Webhooks
  slug: atrato-webhooks
collections:
- collection_type: open
  name: Atrato Partners Ecommerce API
  slug: open-atrato-ecommerce-api
- collection_type: open
  name: Atrato Partners Ecommerce Integration API
  slug: open-atrato-integration-api
common:
- group: other
  href: https://artifacts.apis.io/atrato/capabilities/atrato-capability-edges.yml
  title: Atrato Business Capability Map
  type: CapabilityMap
  url: capabilities/atrato-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.atratopago.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.atratopago.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atratopago.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atratopago.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atratopago.com/reference/recepción-de-pagos
- group: auth
  href: https://artifacts.apis.io/atrato/authentication/atrato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atrato-authentication.yml
- group: docs
  href: https://artifacts.apis.io/atrato/openapi/_original/atrato-partners-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/atrato-partners-openapi.yml
- group: other
  href: https://artifacts.apis.io/atrato/overlays/atrato-partners-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atrato-partners-overlay.yaml
- group: design
  href: https://artifacts.apis.io/atrato/errors/atrato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atrato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atrato/conventions/atrato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atrato-conventions.yml
- group: design
  href: https://artifacts.apis.io/atrato/data-model/atrato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atrato-data-model.yml
- group: design
  href: https://artifacts.apis.io/atrato/conformance/atrato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atrato-conformance.yml
- group: design
  href: https://artifacts.apis.io/atrato/lifecycle/atrato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atrato-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/atrato/mcp/atrato-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/atrato-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atrato/agentic-access/atrato-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atrato-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/atrato/llms/atrato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atrato-llms.txt
- group: start
  href: https://artifacts.apis.io/atrato/sandbox/atrato-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/atrato-sandbox.yml
- group: design
  href: https://artifacts.apis.io/atrato/asyncapi/atrato-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atrato-webhooks.yml
- group: design
  href: https://artifacts.apis.io/atrato/components/atrato-components.yml
  title: ''
  type: Components
  url: components/atrato-components.yml
- group: agent
  href: https://artifacts.apis.io/atrato/skills/atrato-cash-in-register-payment.md
  title: ''
  type: AgentSkill
  url: skills/atrato-cash-in-register-payment.md
- group: agent
  href: https://artifacts.apis.io/atrato/skills/atrato-ecommerce-generate-order.md
  title: ''
  type: AgentSkill
  url: skills/atrato-ecommerce-generate-order.md
- group: auth
  href: https://artifacts.apis.io/atrato/security/atrato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atrato-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.atratopago.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.atratopago.com/soporte-y-ayuda
- group: start
  title: ''
  type: SignUp
  url: https://app.atratopago.com/v3/accounts/register?LP=true
- group: start
  title: ''
  type: Login
  url: https://app.atratopago.com/v3/accounts/getStarted
- group: commercial
  title: ''
  type: TermsOfService
  url: https://s3.us-west-2.amazonaws.com/cdn.atratopago.com/Términos+y+Condiciones.+Atrato+Technologies..+2025.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3.us-west-2.amazonaws.com/cdn.atratopago.com/Aviso+de+Privacidad+Atrato+Technologies.+2026.pdf
- group: other
  href: https://artifacts.apis.io/atrato/privacy/atrato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atrato-privacy-policy.yml
created: '2026-07-17'
description: Atrato (Atrato Technologies S.A.P.I. de C.V., atratopago.com) is a Mexican fintech offering buy-now-pay-later (BNPL) point-of-sale financing. Affiliated merchants let shoppers split purchases of up to $200,000 MXN into installments of up to 24 months, without a credit or debit card, with approval in minutes. Atrato serves furniture, healthcare, mobility, construction, motorcycle, appliance and other verticals, and is regulated by PROFECO. Its Atrato Partners platform exposes a REST integration API (api-partners) covering in-store cash-in payment collection and ecommerce checkout order generation, plus status/disbursement webhooks and WooCommerce, Shopify and Magento plugins. This profile was enriched from Atrato's public developer documentation at docs.atratopago.com.
image: https://www.atratopago.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Atrato
nav: Providers
network: true
overview: 'Atrato publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ecommerce API and Integration API. Tagged areas include Company, Fintech, Payments, Buy Now Pay Later, and Lending.


  The Atrato catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Atrato''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, engineering blog, support, and 23 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Atrato API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 3
  slug: atrato-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atrato/atrato-2026-07-25T201622.png
security:
- kind: authentication
  name: Atrato Authentication
  slug: atrato-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Atrato Domain Security
  slug: atrato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Register an in-store cash-in payment
  slug: atrato-cash-in-register-payment
  url: https://artifacts.apis.io/atrato/skills/atrato-cash-in-register-payment.md
- name: Generate an ecommerce BNPL checkout order
  slug: atrato-ecommerce-generate-order
  url: https://artifacts.apis.io/atrato/skills/atrato-ecommerce-generate-order.md
slug: atrato
tags:
- Company
- Fintech
- Payments
- Buy Now Pay Later
- Lending
- Mexico
- Point-of-Sale
- E-Commerce
website: https://www.atratopago.com/
---
