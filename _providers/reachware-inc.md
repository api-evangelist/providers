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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.reachware.com
  baseurl_source: declared
  description: Card save / tokenization flows
  name: Reachware Inc. Cards API
  slug: reachware-inc-cards-api
- baseURL: https://api.reachware.com
  baseurl_source: declared
  description: Request payments, retrieve payment details, and refunds
  name: Reachware Inc. Payments API
  slug: reachware-inc-payments-api
artifact_total: 9
collections:
- collection_type: open
  name: Reach Pay Cards API
  slug: open-reachware-inc-cards-api
- collection_type: open
  name: Reach Pay Cards Payments API
  slug: open-reachware-inc-payments-api
common:
- group: company
  title: ''
  type: Blog
  url: https://reachware.com/blog
- group: other
  href: https://artifacts.apis.io/reachware-inc/capabilities/reachware-inc-capability-edges.yml
  title: Reachware Business Capability Map
  type: CapabilityMap
  url: capabilities/reachware-inc-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/reachware-inc/openapi/_original/reachware-inc-reachpay-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/reachware-inc-reachpay-openapi.yml
- group: other
  href: https://artifacts.apis.io/reachware-inc/overlays/reachware-inc-reachpay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reachware-inc-reachpay-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/reachware-inc/authentication/reachware-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reachware-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reachware-inc/security/reachware-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachware-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/reachware-inc/mcp/reachware-inc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reachware-inc-mcp.yml
- group: design
  href: https://artifacts.apis.io/reachware-inc/errors/reachware-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reachware-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reachware-inc/conventions/reachware-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reachware-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachware-inc/data-model/reachware-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachware-inc-data-model.yml
- group: start
  href: https://artifacts.apis.io/reachware-inc/sandbox/reachware-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reachware-inc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/reachware-inc/conformance/reachware-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachware-inc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reachware-inc/conformance/reachware-inc-conformance.yml
  title: ''
  type: Compliance
  url: conformance/reachware-inc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reachware-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reachware-inc/llms/reachware-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reachware-inc-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reachware.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reachware.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reachware.com/reference/reach-pay-checkout.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reachware.com/docs/getting-started.md
- group: operate
  title: ''
  type: Support
  url: mailto:support@reachware.com
- group: start
  title: ''
  type: Login
  url: https://app.reachware.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reachware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reachware.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://reachware.com
- group: other
  href: https://artifacts.apis.io/reachware-inc/privacy/reachware-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reachware-inc-privacy-policy.yml
created: '2026-07-17'
description: Reachware is an Integration Platform as a Service (iPaaS) that lets separate SaaS and business systems operate as one connected ecosystem, with 200+ prebuilt connectors to systems like NetSuite, QuickBooks, Microsoft Dynamics 365, Odoo, SAP, Oracle, Magento, Zid and Qoyod. Alongside the core platform it ships Reach Pay (a payment API for Saudi Arabia payment gateways), Reachware Fatoora (ZATCA e-invoicing), and extension modules for banking, HR, inventory, loyalty and property management. Reach Pay exposes a hosted-redirect REST API for requesting payments, retrieving payment details, refunds and card tokenization. Reachware reports 3,500+ active subscriptions, 300+ customers, 100M+ transactions, and is CMMI Level 3 certified. It was surfaced as a portfolio company of 500 Global and profiled by the API Evangelist enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reachware-inc.png
layout: provider
modified: '2026-10-06'
name: Reachware
nav: Providers
network: true
overview: 'Reachware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Inc. Cards API and Inc. Payments API. Tagged areas include Company, Payments, iPaaS, Integration, and Fintech.


  The Reachware catalog on APIs.io includes 1 Spectral governance ruleset.


  Reachware''s developer surface includes engineering blog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Reachware API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: reachware-inc-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 19.5
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 54.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 40.0
  provenance:
    conformance: first-party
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reachware-inc/reachware-inc-2026-08-17T081449.png
security:
- kind: authentication
  name: Reachware Authentication
  slug: reachware-inc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reachware Domain Security
  slug: reachware-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Accept a payment with Reach Pay
  slug: reachware-inc-accept-a-payment
  url: https://artifacts.apis.io/reachware-inc/skills/reachware-inc-accept-a-payment.md
- name: Refund a Reach Pay payment
  slug: reachware-inc-refund-a-payment
  url: https://artifacts.apis.io/reachware-inc/skills/reachware-inc-refund-a-payment.md
slug: reachware-inc
tags:
- Company
- Payments
- iPaaS
- Integration
- Fintech
- Payment Gateway
- Tokenization
- Saudi Arabia
website: https://reachware.com
---
