---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Workist Agentic Access
  operation_count: 63
  slug: workist-agentic-access
  summary_line: 63 operations · 47 acting
api_count: 1
apis:
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Delivery Notes API from Workist — 5 operation(s) for delivery notes.
  name: Workist Delivery Notes API
  slug: workist-delivery-notes-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Invoices API from Workist — 5 operation(s) for invoices.
  name: Workist Invoices API
  slug: workist-invoices-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The List Of Services API from Workist — 6 operation(s) for list of services.
  name: Workist List Of Services API
  slug: workist-list-of-services-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Master Data API from Workist — 12 operation(s) for master data.
  name: Workist Master Data API
  slug: workist-master-data-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Order Confirmations API from Workist — 5 operation(s) for order confirmations.
  name: Workist Order Confirmations API
  slug: workist-order-confirmations-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Orders API from Workist — 5 operation(s) for orders.
  name: Workist Orders API
  slug: workist-orders-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Property Bills API from Workist — 5 operation(s) for property bills.
  name: Workist Property Bills API
  slug: workist-property-bills-api
- baseURL: https://api.workist.com/api/v1
  baseurl_source: declared
  description: The Rfq API from Workist — 5 operation(s) for rfq.
  name: Workist Rfq API
  slug: workist-rfq-api
artifact_total: 24
collections:
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes API
  slug: open-workist-delivery-notes-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Invoices API
  slug: open-workist-invoices-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes List Of Services API
  slug: open-workist-list-of-services-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Master Data API
  slug: open-workist-master-data-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Order Confirmations API
  slug: open-workist-order-confirmations-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Orders API
  slug: open-workist-orders-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Property Bills API
  slug: open-workist-property-bills-api
- collection_type: open
  name: Workist Integrations & Developer Delivery Notes Rfq API
  slug: open-workist-rfq-api
common:
- group: commercial
  href: https://artifacts.apis.io/workist/plans/workist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workist-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/workist/capabilities/workist-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/workist-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workist/agentic-access/workist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workist/security/workist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workist/authentication/workist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workist-authentication.yml
- group: agent
  href: https://artifacts.apis.io/workist/llms/workist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workist-llms.txt
- group: agent
  href: https://artifacts.apis.io/workist/well-known/workist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workist-well-known.yml
- group: agent
  href: https://artifacts.apis.io/workist/mcp/workist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workist-mcp.yml
- group: other
  href: https://artifacts.apis.io/workist/overlays/workist-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workist-integrations-overlay.yaml
- group: design
  href: https://artifacts.apis.io/workist/conformance/workist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workist-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workist.com/en
- group: design
  href: https://artifacts.apis.io/workist/errors/workist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workist/lifecycle/workist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workist/conventions/workist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workist-conventions.yml
- group: design
  href: https://artifacts.apis.io/workist/data-model/workist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workist-data-model.yml
- group: agent
  href: https://artifacts.apis.io/workist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.workist.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.workist.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.workist.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.workist.com/v1/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.workist.com/en/docs/api-documentation/quickstart/
- group: start
  title: ''
  type: Login
  url: https://wb.workist.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workist.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.workist.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.workist.com/en/docs/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workist
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workist.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workist.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workist.com/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/workist/terms/workist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workist/privacy/workist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workist/compliance/workist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workist-compliance.yml
- group: other
  href: https://artifacts.apis.io/workist/eligibility/workist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workist/ai-preferences/workist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workist-ai-preferences.yml
created: '2026-07-17'
description: Workist is a Berlin-based AI document-automation company whose WorKI system automates B2B order entry and inquiry handling — extracting data from emails and PDFs, validating it against ERP master data, and writing structured transactions back into 20+ ERP systems such as SAP S/4HANA, Microsoft Dynamics 365, Oracle NetSuite, and Sage. The Workist Integrations & Developer API is a bearer-token REST API for uploading documents (orders, invoices, delivery notes, order confirmations, RFQs, property bills, lists of services), retrieving processed results, and importing ERP master data in batches.
finops:
- has_sources: true
  method: derived
  name: Workist Finops
  primary_unit: ''
  service_category: ''
  slug: workist-finops
  template: true
image: https://docs.workist.com/img/workist_icon.svg
layout: provider
modified: '2026-07-21'
name: Workist
nav: Providers
network: true
overview: 'Workist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Delivery Notes API, Invoices API, List Of Services API, and 5 more. Tagged areas include Documents, Document Processing, Artificial Intelligence, Automation, and Order.


  The Workist catalog on APIs.io includes 1 Spectral governance ruleset.


  Workist''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 27 more developer resources.'
plans:
- name: Workist Plans Pricing
  plan_count: 6
  slug: workist-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Workist API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 2
  slug: workist-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.22
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workist/workist-2026-08-17T082941.png
security:
- kind: authentication
  name: Workist Authentication
  slug: workist-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workist Domain Security
  slug: workist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Import ERP master data into Workist
  slug: workist-import-master-data
- name: Process orders through Workist
  slug: workist-process-orders
slug: workist
tags:
- Documents
- Document Processing
- Artificial Intelligence
- Automation
- Order
- Invoices
- ERP
- B2B
- Master Data
website: https://www.workist.com
---
