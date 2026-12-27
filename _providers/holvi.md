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
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Holvi Agentic Access
  operation_count: 9
  slug: holvi-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.psd2.holvi.com
  baseurl_source: declared
  description: AISP endpoints - read Holvi customer payment accounts and payments.
  name: Holvi Account Information API
  slug: holvi-account-information-api
- baseURL: https://api.psd2.holvi.com
  baseurl_source: declared
  description: PSU authentication and consent token exchange.
  name: Holvi Consent API
  slug: holvi-consent-api
- baseURL: https://api.psd2.holvi.com
  baseurl_source: declared
  description: PISP endpoints - initiate and confirm SEPA / SEPA Instant / SWIFT payments.
  name: Holvi Payment Initiation API
  slug: holvi-payment-initiation-api
- baseURL: https://api.psd2.holvi.com
  baseurl_source: declared
  description: TPP certificate lifecycle.
  name: Holvi Third Party Provider API
  slug: holvi-third-party-provider-api
artifact_total: 24
collections:
- collection_type: open
  name: Holvi PSD2 Account Information API
  slug: open-holvi-account-information-api
- collection_type: open
  name: Holvi PSD2 Account Information Consent API
  slug: open-holvi-consent-api
- collection_type: open
  name: Holvi PSD2 Account Information Payment Initiation API
  slug: open-holvi-payment-initiation-api
- collection_type: open
  name: Holvi PSD2 Account Information Third Party Provider API
  slug: open-holvi-third-party-provider-api
common:
- group: commercial
  href: https://artifacts.apis.io/holvi/finops/holvi-finops.yml
  title: ''
  type: FinOps
  url: finops/holvi-finops.yml
- group: design
  href: https://artifacts.apis.io/holvi/rules/holvi-rules.yml
  title: ''
  type: Spectral
  url: rules/holvi-rules.yml
- group: design
  href: https://artifacts.apis.io/holvi/json-ld/holvi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/holvi-context.jsonld
- group: design
  href: https://artifacts.apis.io/holvi/vocabulary/holvi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/holvi-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/holvi/hosts/holvi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/holvi-hosts.yml
- group: other
  href: https://artifacts.apis.io/holvi/vendors/holvi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/holvi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.holvi.com/
- group: auth
  title: ''
  type: Security
  url: https://www.holvi.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.holvi.com/fi-en/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.holvi.com/rss.xml
- group: commercial
  href: https://artifacts.apis.io/holvi/plans/holvi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holvi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/holvi/capabilities/holvi-capability-edges.yml
  title: Holvi Business Capability Map
  type: X-CapabilityMap
  url: capabilities/holvi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/holvi/agentic-access/holvi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holvi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/holvi/authentication/holvi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holvi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/holvi/security/holvi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holvi-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/holvi/openapi/_original/holvi-psd2-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/holvi-psd2-openapi.yml
- group: design
  href: https://artifacts.apis.io/holvi/conventions/holvi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/holvi-conventions.yml
- group: design
  href: https://artifacts.apis.io/holvi/errors/holvi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/holvi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/holvi/lifecycle/holvi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/holvi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/holvi/conformance/holvi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holvi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/holvi/well-known/holvi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holvi-well-known.yml
- group: agent
  href: https://artifacts.apis.io/holvi/mcp/holvi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/holvi-mcp.yml
- group: design
  href: https://artifacts.apis.io/holvi/data-model/holvi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/holvi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/holvi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.holvi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://holvi-developer.zendesk.com/hc/en-gb
- group: docs
  title: ''
  type: Documentation
  url: https://holvi.github.io/psd2-api/
- group: docs
  title: ''
  type: APIReference
  url: https://holvi.github.io/psd2-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://holvi.github.io/psd2-api/initial_steps/index.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://holvi.github.io/psd2-api/changelog.html
- group: operate
  title: ''
  type: Support
  url: https://support.holvi.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://blog.holvi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holvi
- group: commercial
  title: ''
  type: Pricing
  url: https://www.holvi.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://login.app.holvi.com/register
- group: start
  title: ''
  type: Login
  url: https://login.app.holvi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.holvi.com/hc/en-gb/articles/33569262656402-Terms-of-Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.holvi.com/hc/en-gb/articles/29831985498258-Privacy-Notice
- group: commercial
  href: https://artifacts.apis.io/holvi/terms/holvi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/holvi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/holvi/privacy/holvi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/holvi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/holvi/eligibility/holvi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/holvi-eligibility.yml
created: '2026-07-17'
description: Holvi is a Finnish digital business-banking service for freelancers, founders and small businesses, founded in Helsinki in 2011 and operating as a regulated Authorised Payment Institution supervised by the Finnish Financial Supervisory Authority. It combines a business account with its own IBAN, a Holvi Business Mastercard, invoicing, expense tracking, VAT calculation and bookkeeping preparation in one dashboard, serving more than 150,000 businesses across Europe with a focus on Finland, Germany and Austria. For developers, Holvi publishes a PSD2 API v2.0 for licensed Third Party Providers, exposing account information (AISP) and payment initiation (PISP, SEPA / SEPA Instant / SWIFT) with Strong Customer Authentication and optional Verification of Payee.
finops:
- has_sources: true
  method: derived
  name: Holvi Finops
  primary_unit: ''
  service_category: ''
  slug: holvi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/holvi.png
json_schemas:
- name: ConsentTokenResponse
  property_count: 3
  slug: holvi-consent-token-response
- name: PaginatedPayments
  property_count: 4
  slug: holvi-paginated-payments
- name: PaymentAccount
  property_count: 10
  slug: holvi-payment-account
- name: PaymentInitiationRequest
  property_count: 11
  slug: holvi-payment-initiation-request
- name: Payment
  property_count: 14
  slug: holvi-payment
- name: VopPendingResponse
  property_count: 3
  slug: holvi-vop-pending-response
jsonld:
- class_count: 9
  name: Holvi Context
  property_count: 49
  slug: holvi-context
layout: provider
modified: '2026-10-06'
name: Holvi
nav: Providers
network: true
overview: 'Holvi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account Information API, Consent API, Payment Initiation API, and 1 more. Tagged areas include Company, Banking, Fintech, Payments, and Business Banking.


  The Holvi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Holvi''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, support, engineering blog, and 34 more developer resources.'
plans:
- name: Holvi Plans Pricing
  plan_count: 0
  slug: holvi-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Holvi API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: holvi-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 20.4
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.53
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/holvi/holvi-2026-07-25T221323.png
security:
- kind: authentication
  name: Holvi Authentication
  slug: holvi-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Holvi Domain Security
  slug: holvi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: initiate-a-holvi-sepa-payment-pisp
  slug: holvi-initiate-sepa-payment
  url: https://artifacts.apis.io/holvi/skills/holvi-initiate-sepa-payment.md
- name: read-holvi-account-information-aisp
  slug: holvi-read-account-information
  url: https://artifacts.apis.io/holvi/skills/holvi-read-account-information.md
- name: Verify payee then pay (VOP)
  slug: holvi-verify-payee-and-pay
  url: https://artifacts.apis.io/holvi/skills/holvi-verify-payee-and-pay.md
slug: holvi
tags:
- Company
- Banking
- Fintech
- Payments
- Business Banking
- PSD2
- Open Banking
- SEPA
- Finland
website: https://www.holvi.com/
---
