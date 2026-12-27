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
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: OrdoGrid Agentic Access
  operation_count: 79
  slug: ordogrid-agentic-access
  summary_line: 79 operations · 39 acting
api_count: 1
apis:
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Company-scoped customer records used as document recipients.
  name: OrdoGrid Clients API
  slug: ordogrid-clients-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Legal credit notes linked to an existing or externally issued invoice.
  name: OrdoGrid Credit Notes API
  slug: ordogrid-credit-notes-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Loyalty programs, members, balances, ledger, rewards and cards.
  name: OrdoGrid Fidelity API
  slug: ordogrid-fidelity-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Invoice creation, recovery, lifecycle and PDF documents.
  name: OrdoGrid Invoices API
  slug: ordogrid-invoices-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: API identity, capabilities, scope catalogue and public specification.
  name: OrdoGrid Meta API
  slug: ordogrid-meta-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Confirmed financial movements, reversals, refunds and settlement history.
  name: OrdoGrid Payments API
  slug: ordogrid-payments-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: UBL transmission, exchanged archives, inbox and participant directory.
  name: OrdoGrid Peppol API
  slug: ordogrid-peppol-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Quote creation, recovery, lifecycle and PDF documents.
  name: OrdoGrid Quotes API
  slug: ordogrid-quotes-api
- baseURL: https://ordogrid.com/api/v1
  baseurl_source: declared
  description: Paid-on-the-spot receipt documents and their payment details.
  name: OrdoGrid Receipts API
  slug: ordogrid-receipts-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/ordogrid/capabilities/ordogrid-capability-edges.yml
  title: OrdoGrid Business Capability Map
  type: CapabilityMap
  url: capabilities/ordogrid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ordogrid/agentic-access/ordogrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ordogrid-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ordogrid/plans/ordogrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ordogrid-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/rules/ordogrid-rules.yml
  title: ''
  type: Spectral
  url: rules/ordogrid-rules.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/json-ld/ordogrid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ordogrid-context.jsonld
- group: design
  href: https://artifacts.apis.io/ordogrid/vocabulary/ordogrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ordogrid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ordogrid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/data-model/ordogrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ordogrid-data-model.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/conventions/ordogrid-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ordogrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/conventions/ordogrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ordogrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/errors/ordogrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ordogrid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ordogrid/conformance/ordogrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ordogrid-conformance.yml
- group: other
  href: https://artifacts.apis.io/ordogrid/hosts/ordogrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ordogrid-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://ordogrid.com/login
- group: auth
  href: https://artifacts.apis.io/ordogrid/authentication/ordogrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ordogrid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ordogrid/security/ordogrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordogrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ordogrid.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://ordogrid.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://ordogrid.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ordogrid.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordogrid.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://ordogrid.com/en/help
- group: commercial
  href: https://artifacts.apis.io/ordogrid/terms/ordogrid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ordogrid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ordogrid/privacy/ordogrid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ordogrid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ordogrid/eligibility/ordogrid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ordogrid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ordogrid/data-license/ordogrid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ordogrid-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://ordogrid.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: OrdoGrid provides a cloud‑based invoicing and business document platform tailored for Belgian companies. It supports Peppol e‑invoicing, allowing unlimited incoming invoices and a limited number of outgoing invoices on its free forever plan. The service also includes project management tools, quote generation, and compliance features for Belgian e‑reporting regulations. Designed as a SaaS solution, OrdoGrid aims to simplify financial workflows for small and medium enterprises in Belgium.
finops:
- has_sources: true
  method: derived
  name: OrdoGrid Finops
  primary_unit: subscription
  service_category: ''
  slug: ordogrid-finops
  template: false
image: https://ordogrid.com/social-image/en
json_schemas:
- name: ApiIdentity
  property_count: 4
  slug: ordogrid-api-identity
- name: ClientCreate
  property_count: 16
  slug: ordogrid-client-create
- name: ClientPage
  property_count: 3
  slug: ordogrid-client-page
- name: Client
  property_count: 9
  slug: ordogrid-client
- name: ClientUpdate
  property_count: 16
  slug: ordogrid-client-update
- name: CreditNoteCreate
  property_count: 19
  slug: ordogrid-credit-note-create
- name: CreditNoteUpdate
  property_count: 17
  slug: ordogrid-credit-note-update
- name: Document
  property_count: 35
  slug: ordogrid-document
- name: FidelityMember
  property_count: 20
  slug: ordogrid-fidelity-member
- name: FidelityProgram
  property_count: 2
  slug: ordogrid-fidelity-program
- name: FidelityProgramWrite
  property_count: 4
  slug: ordogrid-fidelity-program-write
- name: FidelityRewardCreate
  property_count: 13
  slug: ordogrid-fidelity-reward-create
- name: FidelityReward
  property_count: 16
  slug: ordogrid-fidelity-reward
- name: FidelityRewardUpdate
  property_count: 13
  slug: ordogrid-fidelity-reward-update
- name: InvoiceCreate
  property_count: 18
  slug: ordogrid-invoice-create
- name: MovementHistory
  property_count: 4
  slug: ordogrid-movement-history
- name: MovementLookup
  property_count: 3
  slug: ordogrid-movement-lookup
- name: MovementResult
  property_count: 3
  slug: ordogrid-movement-result
- name: OpenApiDocument
  property_count: 5
  slug: ordogrid-open-api-document
- name: PaymentCreate
  property_count: 6
  slug: ordogrid-payment-create
- name: QuoteCreate
  property_count: 17
  slug: ordogrid-quote-create
- name: ReceiptCreate
  property_count: 19
  slug: ordogrid-receipt-create
- name: ReversalCreate
  property_count: 3
  slug: ordogrid-reversal-create
- name: ScopeList
  property_count: 2
  slug: ordogrid-scope-list
jsonld:
- class_count: 89
  name: Ordogrid Context
  property_count: 222
  slug: ordogrid-context
layout: provider
modified: '2026-11-02'
name: OrdoGrid
nav: Providers
network: true
overview: 'OrdoGrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Clients API, Credit Notes API, Fidelity API, and 6 more. Tagged areas include Invoicing, Peppol, Belgium, Software-as-a-Service, and Business Documents.


  The OrdoGrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OrdoGrid''s developer surface includes authentication, documentation, pricing, support, and 22 more developer resources.'
plans:
- name: OrdoGrid Plans Pricing
  plan_count: 3
  slug: ordogrid-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: OrdoGrid Rate Limits
  slug: ordogrid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: OrdoGrid API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 12
  slug: ordogrid-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.22
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 31.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: OrdoGrid Authentication
  slug: ordogrid-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OrdoGrid Domain Security
  slug: ordogrid-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: ordogrid-client-management
  slug: ordogrid-client-management
  url: https://artifacts.apis.io/ordogrid/skills/ordogrid-client-management.md
slug: ordogrid
tags:
- Invoicing
- Peppol
- Belgium
- Software-as-a-Service
- Business Documents
website: https://ordogrid.com/en
---
