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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Lexio Agentic Access
  operation_count: 93
  slug: lexio-rent-agentic-access
  summary_line: 93 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Catégories, lieux, options, franchises, cautions et forfaits kilométriques proposés à la location.
  name: Lexio Catalogue API
  slug: lexio-rent-catalogue-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Fiches des clients particuliers et entreprises.
  name: Lexio Clients API
  slug: lexio-rent-clients-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: 'Remise des clés et retour du véhicule : kilométrage, carburant, photos, état des lieux.'
  name: Lexio Départ et retour API
  slug: lexio-rent-d-part-et-retour-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Alertes et historique d’entretien des véhicules.
  name: Lexio Entretien API
  slug: lexio-rent-entretien-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Véhicules, leur archivage et leurs indisponibilités.
  name: Lexio Flotte API
  slug: lexio-rent-flotte-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: 'Les contrats de location : création, lecture, modification de notes, annulation, suppression et contrat.'
  name: Lexio Locations API
  slug: lexio-rent-locations-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Changer les dates, le véhicule, la couverture, le titulaire ou les options d’une location.
  name: Lexio Modifications API
  slug: lexio-rent-modifications-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: 'Disponibilités et devis : ce qui est réservable, à quel prix, avant de créer une location.'
  name: Lexio Offre API
  slug: lexio-rent-offre-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: 'Réglages de l’organisation liée à la clé : devise, fuseau, TVA, horaires, règles de réservation.'
  name: Lexio Organisation API
  slug: lexio-rent-organisation-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Encaissements, cautions et remboursements enregistrés sur une location.
  name: Lexio Paiements API
  slug: lexio-rent-paiements-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Saisons, remises de durée, paliers de délai et réglages de prix.
  name: Lexio Tarification API
  slug: lexio-rent-tarification-api
- baseURL: https://api.lexio.rent/api/external/v1
  baseurl_source: declared
  description: Flux des changements à relire pour synchroniser votre système, sans webhook.
  name: Lexio Événements API
  slug: lexio-rent-v-nements-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/lexio-rent/capabilities/lexio-rent-capability-edges.yml
  title: Lexio Business Capability Map
  type: CapabilityMap
  url: capabilities/lexio-rent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lexio-rent/agentic-access/lexio-rent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lexio-rent-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/rules/lexio-rent-rules.yml
  title: ''
  type: Spectral
  url: rules/lexio-rent-rules.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/json-ld/lexio-rent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexio-rent-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexio-rent/vocabulary/lexio-rent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexio-rent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lexio-rent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/data-model/lexio-rent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexio-rent-data-model.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/conventions/lexio-rent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lexio-rent-conventions.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/conventions/lexio-rent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lexio-rent-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://lexio.rent/mentions-legales
- group: design
  href: https://artifacts.apis.io/lexio-rent/errors/lexio-rent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexio-rent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lexio-rent/conformance/lexio-rent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexio-rent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexio-rent/llms/lexio-rent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexio-rent-llms.txt
- group: other
  href: https://artifacts.apis.io/lexio-rent/a2a/lexio-rent-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lexio-rent-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lexio-rent/well-known/lexio-rent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lexio-rent-security.txt
- group: agent
  href: https://artifacts.apis.io/lexio-rent/well-known/lexio-rent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexio-rent-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexio-rent/hosts/lexio-rent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexio-rent-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexio-rent/vendors/lexio-rent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexio-rent-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.lexio.rent/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lexio.rent/api-reference/organisation/get-organization
- group: auth
  href: https://artifacts.apis.io/lexio-rent/authentication/lexio-rent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexio-rent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lexio-rent/security/lexio-rent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lexio-rent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lexio-rent/security/lexio-rent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexio-rent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexio.rent/logiciel-location-voiture
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lexio.rent
- group: company
  title: ''
  type: Blog
  url: https://lexio.rent/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lexio.rent/tarifs
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lexio.rent/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.lexio.rent/.well-known/skills/index.json
created: '2026-11-10'
description: Lexio provides a cloud‑based car rental management platform for professional vehicle rental companies. It offers planning, contracts, photo‑based vehicle condition reports, invoicing, and a 14‑day free trial. The solution is hosted in Paris (AWS) with optional EU‑based providers, ensures data encryption in transit and at rest, and guarantees customers retain ownership of their data.
image: https://lexio.rent/opengraph-image.png
json_schemas:
- name: Balance
  property_count: 5
  slug: lexio-rent-balance
- name: Category
  property_count: 11
  slug: lexio-rent-category
- name: Customer
  property_count: 22
  slug: lexio-rent-customer
- name: Deductible
  property_count: 11
  slug: lexio-rent-deductible
- name: Deposit
  property_count: 11
  slug: lexio-rent-deposit
- name: DurationDiscount
  property_count: 6
  slug: lexio-rent-duration-discount
- name: Event
  property_count: 4
  slug: lexio-rent-event
- name: Inspection
  property_count: 10
  slug: lexio-rent-inspection
- name: InvoiceRef
  property_count: 6
  slug: lexio-rent-invoice-ref
- name: Invoice
  property_count: 19
  slug: lexio-rent-invoice
- name: LeadTimeTier
  property_count: 7
  slug: lexio-rent-lead-time-tier
- name: Location
  property_count: 6
  slug: lexio-rent-location
- name: MaintenanceAlert
  property_count: 12
  slug: lexio-rent-maintenance-alert
- name: MaintenanceOperation
  property_count: 12
  slug: lexio-rent-maintenance-operation
- name: MaintenanceRecord
  property_count: 12
  slug: lexio-rent-maintenance-record
- name: MileagePackage
  property_count: 10
  slug: lexio-rent-mileage-package
- name: Option
  property_count: 15
  slug: lexio-rent-option
- name: Organization
  property_count: 13
  slug: lexio-rent-organization
- name: Payment
  property_count: 14
  slug: lexio-rent-payment
- name: PricingSettings
  property_count: 5
  slug: lexio-rent-pricing-settings
- name: Quote
  property_count: 20
  slug: lexio-rent-quote
- name: Rental
  property_count: 29
  slug: lexio-rent-rental
- name: SeasonCalendarMonth
  property_count: 3
  slug: lexio-rent-season-calendar-month
- name: Season
  property_count: 6
  slug: lexio-rent-season
- name: Vehicle
  property_count: 37
  slug: lexio-rent-vehicle
jsonld:
- class_count: 102
  name: Lexio Rent Context
  property_count: 256
  slug: lexio-rent-context
layout: provider
modified: '2026-11-10'
name: Lexio
nav: Providers
network: true
overview: 'Lexio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Catalogue API, Clients API, Départ et retour API, and 9 more. Tagged areas include Car Rental, Software-as-a-Service, Fleet Management, French, and B2B.


  The Lexio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lexio''s developer surface includes API reference, authentication, documentation, engineering blog, pricing, and 24 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Lexio API Rules
  rule_count: 72
  severity_counts:
    error: 64
    hint: 0
    info: 2
    warn: 6
  slug: lexio-rent-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lexio-rent/lexio-rent-2026-12-08T224522.png
security:
- kind: authentication
  name: Lexio Authentication
  slug: lexio-rent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lexio Domain Security
  slug: lexio-rent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lexio Vulnerability Disclosure
  slug: lexio-rent-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: lexio-rent-create-and-retrieve-rental
  slug: lexio-rent-create-and-retrieve-rental
  url: https://artifacts.apis.io/lexio-rent/skills/lexio-rent-create-and-retrieve-rental.md
- name: lexio-rent-create-quote-flow
  slug: lexio-rent-create-quote-flow
  url: https://artifacts.apis.io/lexio-rent/skills/lexio-rent-create-quote-flow.md
- name: lexio-rent-get-customer
  slug: lexio-rent-get-customer
  url: https://artifacts.apis.io/lexio-rent/skills/lexio-rent-get-customer.md
- name: lexio-rent-modify-rental
  slug: lexio-rent-modify-rental
  url: https://artifacts.apis.io/lexio-rent/skills/lexio-rent-modify-rental.md
- name: lexio-rent-record-payment
  slug: lexio-rent-record-payment
  url: https://artifacts.apis.io/lexio-rent/skills/lexio-rent-record-payment.md
slug: lexio-rent
tags:
- Car Rental
- Software-as-a-Service
- Fleet Management
- French
- B2B
website: https://lexio.rent/logiciel-location-voiture
---
