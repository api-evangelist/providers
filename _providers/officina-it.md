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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: officina.it Agentic Access
  operation_count: 200
  slug: officina-it-agentic-access
  summary_line: 200 operations · 99 acting
api_count: 1
apis:
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Read-only catalog for the line-item editor: articles back both the magazzino (parts) and the listino manodopera (labor), plus the company VAT rates its IVA picker offers. Multi-tenant: scoped to the a'
  name: officina.it Articles API
  slug: officina-it-articles-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Endpoints that exchange credentials for a mobile bearer JWT. None of these require auth — they issue it.
  name: officina.it Authentication API
  slug: officina-it-authentication-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Workshop appointments and reminders. Each entry belongs to exactly one company (the caller's) and is owned by the user who created it. Entries may reference an optional Customer, Vehicle, work categor
  name: officina.it Calendar API
  slug: officina-it-calendar-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Cash-flow ledger derived from payments. Each entry is a row in the workshop''s cashbook: an income (from an invoice or worksheet) or an expense (from a supplier bill), carrying a cumulative `running_ba'
  name: officina.it Cash Book API
  slug: officina-it-cashbook-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: The Cestino API from officina.it — 1 operation(s) for cestino.
  name: officina.it Cestino API
  slug: officina-it-cestino-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Credit notes are derivative documents — each one is created FROM an existing invoice. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Cross-company access returns 404, neve'
  name: officina.it Credit Notes API
  slug: officina-it-creditnotes-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'The workshop''s clients. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Cross-company access returns 404, never 403 (don''t leak the existence of other workshops'' customers)'
  name: officina.it Customers API
  slug: officina-it-customers-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Concessionaria: stock e vendite veicoli.'
  name: officina.it Dealership API
  slug: officina-it-dealership-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Fatturazione elettronica (sola lettura).
  name: officina.it Electronic Invoicing API
  slug: officina-it-electronicinvoicing-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Spese e categorie di spesa.
  name: officina.it Expenses API
  slug: officina-it-expenses-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Workshop invoices. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Cross-company access returns 404, never 403. Invoices flow through a draft → issued lifecycle; once issue'
  name: officina.it Invoices API
  slug: officina-it-invoices-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Customer-facing job estimates. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Status flows waiting → accepted / rejected through the `/v1/quotes/{id}/transitions` RPC.'
  name: officina.it Quotes API
  slug: officina-it-quotes-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Scontrini e corrispettivi.
  name: officina.it Receipts API
  slug: officina-it-receipts-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Report e statistiche.
  name: officina.it Reports API
  slug: officina-it-reports-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Impostazioni aziendali, aliquote IVA, sezionali, team.
  name: officina.it Settings API
  slug: officina-it-settings-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Fornitori, ordini e documenti di trasporto.
  name: officina.it Suppliers API
  slug: officina-it-suppliers-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Deposito gomme.
  name: officina.it Tyre Sets API
  slug: officina-it-tyresets-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Vehicles owned (or managed) by workshop clients. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Cross-company access returns 404, never 403. Rental setup (is_rental, renta'
  name: officina.it Vehicles API
  slug: officina-it-vehicles-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Work orders / job cards. Multi-tenant: every endpoint is scoped to the authenticated user''s company. Cross-company access returns 404, never 403. Status changes go through the `/v1/worksheets/{id}/tra'
  name: officina.it Worksheets API
  slug: officina-it-worksheets-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: Vehicle intake / inspection snapshots. Each checkin captures the vehicle's state on arrival (fuel level, kilometres, free-form section notes) and progresses through an `active` → `completed` lifecycle
  name: officina.it Check Ins API
  slug: officina-it-check-ins-api
- baseURL: https://api.officina.it
  baseurl_source: declared
  description: 'Marcatempo: i tempi di lavoro e di attesa registrati sulle schede lavoro, le ore lavorate a confronto con le ore fatturate e la resa. In sola lettura: avviare e fermare i timer resta nell''app.'
  name: officina.it Time Tracking API
  slug: officina-it-time-tracking-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/officina-it/capabilities/officina-it-capability-edges.yml
  title: officina.it Business Capability Map
  type: CapabilityMap
  url: capabilities/officina-it-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/officina-it/agentic-access/officina-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/officina-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/officina-it/rules/officina-it-rules.yml
  title: ''
  type: Spectral
  url: rules/officina-it-rules.yml
- group: design
  href: https://artifacts.apis.io/officina-it/json-ld/officina-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/officina-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/officina-it/vocabulary/officina-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/officina-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/officina-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/officina-it/data-model/officina-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/officina-it-data-model.yml
- group: auth
  href: https://artifacts.apis.io/officina-it/security/officina-it-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/officina-it-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/officina-it/errors/officina-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/officina-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/officina-it/conformance/officina-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/officina-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/officina-it/llms/officina-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/officina-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/officina-it/mcp/officina-it-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/officina-it-mcp.yml
- group: auth
  href: https://artifacts.apis.io/officina-it/well-known/officina-it-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/officina-it-security.txt
- group: agent
  href: https://artifacts.apis.io/officina-it/well-known/officina-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/officina-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/officina-it/hosts/officina-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/officina-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/officina-it/vendors/officina-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/officina-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/officina-it/authentication/officina-it-authentication.yml
  title: ''
  type: Authentication
  url: authentication/officina-it-authentication.yml
- group: auth
  href: https://artifacts.apis.io/officina-it/security/officina-it-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/officina-it-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/officina-it/security/officina-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/officina-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://officina.it/
- group: docs
  title: ''
  type: Documentation
  url: https://officina.it/guide
- group: docs
  title: ''
  type: APIReference
  url: https://api.officina.it/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://officina.it/richiedi-dimostrazione
- group: operate
  title: ''
  type: Support
  url: https://officina.it/contatti
- group: company
  title: ''
  type: Blog
  url: https://officina.it/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://officina.it/prezzi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://officina.it/termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://officina.it/privacy
created: '2026-11-19'
description: Officina.it is an Italian cloud‑based management platform for automotive workshops, tyre shops and body shops. Founded in 2023 by Pizza Digital, it offers scheduling, work orders, invoicing, parts inventory, electronic invoicing integration and customer communication via SMS and WhatsApp. The service runs on Google Cloud in Milan, supports multi‑user teams, and provides APIs for data access and integration.
image: https://cdn.officina.it/og/home-20260810.png
json_schemas:
- name: Checkin
  property_count: 35
  slug: officina-it-checkin
- name: Customer
  property_count: 33
  slug: officina-it-customer
- name: Invoice
  property_count: 41
  slug: officina-it-invoice
- name: Quote
  property_count: 37
  slug: officina-it-quote
- name: Vehicle
  property_count: 38
  slug: officina-it-vehicle
- name: Worksheet
  property_count: 52
  slug: officina-it-worksheet
jsonld:
- class_count: 120
  name: Officina It Context
  property_count: 383
  slug: officina-it-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.officina.it requiring OAuth.
  name: officina.it MCP Server
  slug: officina-it-mcp-yml
modified: '2026-11-19'
name: officina.it
nav: Providers
network: true
overview: 'officina.it publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Articles API, Authentication API, Calendar API, and 18 more. Tagged areas include Company, Automotive, Software-as-a-Service, Management, and Italian.


  The officina.it catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  officina.it''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: officina.it API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 14
  slug: officina-it-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: officina.it Authentication
  slug: officina-it-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: officina.it Domain Security
  slug: officina-it-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: officina.it Vulnerability Disclosure
  slug: officina-it-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: officina-it-article-crud
  slug: officina-it-article-crud
  url: https://artifacts.apis.io/officina-it/skills/officina-it-article-crud.md
- name: officina-it-create-vehicle-stock
  slug: officina-it-create-vehicle-stock
  url: https://artifacts.apis.io/officina-it/skills/officina-it-create-vehicle-stock.md
- name: officina-it-manage-expense-payments
  slug: officina-it-manage-expense-payments
  url: https://artifacts.apis.io/officina-it/skills/officina-it-manage-expense-payments.md
- name: officina-it-manage-financial-account
  slug: officina-it-manage-financial-account
  url: https://artifacts.apis.io/officina-it/skills/officina-it-manage-financial-account.md
- name: officina-it-waste-disposal-quote
  slug: officina-it-waste-disposal-quote
  url: https://artifacts.apis.io/officina-it/skills/officina-it-waste-disposal-quote.md
slug: officina-it
tags:
- Company
- Automotive
- Software-as-a-Service
- Management
- Italian
website: https://officina.it/
---
