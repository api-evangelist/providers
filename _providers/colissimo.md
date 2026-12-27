---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Colissimo Agentic Access
  operation_count: 24
  slug: colissimo-agentic-access
  summary_line: 24 operations · 16 acting
api_count: 4
apis:
- description: Colissimo's delivery-choice / pickup point web service (SOAP) - find pickup and drop-off points by address, coordinates, identifier or token for display in a checkout.
  name: Colissimo Point Retrait API
  slug: colissimo-point-retrait-api
- baseURL: https://ws.colissimo.fr/sls-ws/SlsServiceWSRest/2.0
  baseurl_source: declared
  description: The Description et exemples des méthodes du WS SLS API from Colissimo — 9 operation(s) for description et exemples des méthodes du ws sls.
  name: Colissimo Description et exemples des méthodes du WS SLS API
  phrasing_intents:
  - id: checkGenerateLabel_1
    intent: Check label data without printing
    question: Can I validate a label's data before printing it?
  - id: generateLabel_1
    intent: Generate a shipping label
    question: How do I generate a Colissimo shipping label for a parcel?
  - id: getLabel_1
    intent: Get a shipping label
    question: Can I reprint an existing shipping label?
  - id: generateCN23_1
    intent: Generate a CN23 customs form
    question: How do I generate the CN23 customs form for a parcel?
  - id: getListMailBoxPickingDates_2
    intent: Check mailbox pickup eligibility
    question: Is my address eligible for a mail-box pickup tomorrow?
  - id: generateBordereauByParcelsNumbers_1
    intent: Generate a bordereau for parcels
    question: Can I generate a bordereau for several parcels at once?
  - id: generateToken_1
    intent: Generate a label printing token
    question: Can I get a token to print a label later?
  - id: getProductInter_1
    intent: Get return options for international parcels
    question: Which return options are available for a parcel to a given country?
  phrasing_ops: 9
  slug: colissimo-description-et-exemples-des-m-thodes-du-ws-sls-api
- baseURL: https://ws.colissimo.fr/sls-ws/SlsServiceWSRest/2.0
  baseurl_source: declared
  description: The Génération de bordereau de dépot API from Colissimo — 3 operation(s) for génération de bordereau de dépot.
  name: Colissimo Génération de bordereau de dépot API
  phrasing_intents:
  - id: checkInfoPlanPickup_1
    intent: Check a parcel's pickup plan
    question: Is a parcel ready to be picked up on a given date?
  - id: getListMailBoxPickingDates
    intent: List pickup dates for a sender
    question: Which dates can a sender schedule a pickup?
  - id: planPickup_1
    intent: Schedule a parcel pickup
    question: How do I schedule a pickup for a parcel?
  phrasing_ops: 3
  slug: colissimo-g-n-ration-de-bordereau-de-d-pot-api
- baseURL: https://ws.colissimo.fr/sls-ws/SlsServiceWSRest/2.0
  baseurl_source: declared
  description: 'The SlsInternalService : Services destinés aux applications internes API from Colissimo — 3 operation(s) for slsinternalservice : services destinés aux applications internes.'
  name: 'Colissimo SlsInternalService : Services destinés aux applications internes API'
  phrasing_intents:
  - id: checkInfoPlanPickup_1
    intent: Check a mailbox pickup date for a parcel
    question: Can I check which mailbox pickup date is available for a parcel?
  - id: getListMailBoxPickingDates
    intent: List mailbox pickup dates for a sender
    question: Which mailbox pickup dates are available for a sender?
  - id: planPickup_1
    intent: Plan a mailbox pickup for a parcel
    question: How do I schedule a mailbox pickup for a parcel?
  phrasing_ops: 3
  slug: colissimo-slsinternalservice-services-destin-s-aux-applications-internes-api
- baseURL: https://ws.colissimo.fr/sls-ws/SlsServiceWSRest/2.0
  baseurl_source: declared
  description: 'The SlsServiceWS : documentation API from Colissimo — 9 operation(s) for slsservicews : documentation.'
  name: 'Colissimo SlsServiceWS : documentation API'
  phrasing_intents:
  - id: checkGenerateLabel_1
    intent: Check label data without printing
    question: Can I validate a shipping label's address and customs fields before printing it?
  - id: generateLabel_1
    intent: Create a shipping label
    question: How do I create a shipping label for a parcel?
  - id: getLabel_1
    intent: Get a previously created label
    question: Can I reprint a label I already created?
  - id: generateCN23_1
    intent: Generate a CN23 customs form
    question: How do I generate a customs form for an international shipment?
  - id: getListMailBoxPickingDates_2
    intent: Check mailbox pickup eligibility
    question: Is an address eligible for a mailbox pickup tomorrow?
  - id: generateBordereauByParcelsNumbers_1
    intent: Generate a bordereau for parcels
    question: Can I create a bordereau for several parcels?
  - id: generateToken_1
    intent: Generate a token for reprinting return labels
    question: How do I secure a return label so it can be reprinted at a post office?
  - id: getProductInter_1
    intent: Get return options for an international shipment
    question: What return options are available for an international shipment?
  phrasing_ops: 9
  slug: colissimo-slsservicews-documentation-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/colissimo/capabilities/colissimo-capability-edges.yml
  title: Colissimo Business Capability Map
  type: CapabilityMap
  url: capabilities/colissimo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/colissimo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/colissimo/agentic-access/colissimo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/colissimo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/colissimo/rules/colissimo-rules.yml
  title: ''
  type: Spectral
  url: rules/colissimo-rules.yml
- group: design
  href: https://artifacts.apis.io/colissimo/json-ld/colissimo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/colissimo-context.jsonld
- group: design
  href: https://artifacts.apis.io/colissimo/vocabulary/colissimo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/colissimo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/colissimo/data-model/colissimo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/colissimo-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.laposte.fr/p/Security-Information
- group: design
  href: https://artifacts.apis.io/colissimo/errors/colissimo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/colissimo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/colissimo/conformance/colissimo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/colissimo-conformance.yml
- group: other
  href: https://artifacts.apis.io/colissimo/hosts/colissimo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colissimo-hosts.yml
- group: other
  href: https://artifacts.apis.io/colissimo/vendors/colissimo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colissimo-vendors.yml
- group: build
  href: https://artifacts.apis.io/colissimo/packages/colissimo-packages.yml
  title: ''
  type: SDKs
  url: packages/colissimo-packages.yml
- group: build
  href: https://artifacts.apis.io/colissimo/packages/colissimo-packages.yml
  title: ''
  type: Packages
  url: packages/colissimo-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.colissimo.fr/
- group: auth
  href: https://artifacts.apis.io/colissimo/security/colissimo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/colissimo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/colissimo/security/colissimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colissimo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.colissimo.fr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.colissimo.entreprise.laposte.fr/outils-et-solutions
- group: docs
  title: ''
  type: Documentation
  url: https://www.applications.colissimo.entreprise.laposte.fr/doc-colissimo/redoc-sls/fr
- group: operate
  title: ''
  type: Support
  url: https://www.colissimo.entreprise.laposte.fr/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.colissimo.entreprise.laposte.fr/mentions-legales
created: '2026-10-13'
description: Colissimo is La Poste's parcel delivery brand for France and international shipping. For business shippers it publishes developer web services on ws.colissimo.fr - the Shipping Label Service (SLS, web service d'affranchissement) for labels, CN23 customs forms, bordereaux and pickup planning, available as SOAP (WSDL) and REST (OpenAPI), and the Point Retrait web service (SOAP) for finding pickup and drop-off points - documented in Redoc on the Colissimo Entreprise site.
image: https://www.laposte.fr/ecom/_nuxt/logo-part-vertical.BAUyeuwa.svg
json_schemas:
- name: CheckGenerateLabelRequest
  property_count: 6
  slug: colissimo-check-generate-label-request
- name: GenerateLabelRequest
  property_count: 6
  slug: colissimo-generate-label-request
- name: GenerateLabelRequestV31
  property_count: 6
  slug: colissimo-generate-label-request-v31
- name: GetProductInterRequest
  property_count: 9
  slug: colissimo-get-product-inter-request
- name: PlanPickupRequest
  property_count: 5
  slug: colissimo-plan-pickup-request
- name: Response
  property_count: 17
  slug: colissimo-response
jsonld:
- class_count: 71
  name: Colissimo Context
  property_count: 267
  slug: colissimo-context
layout: provider
modified: '2026-10-13'
name: Colissimo
nav: Providers
network: true
overview: 'Colissimo publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Description et exemples des méthodes du WS SLS API, Génération de bordereau de dépot API, SlsInternalService : Services destinés aux applications internes API, and 2 more. Tagged areas include Company, Shipping, Logistics, Parcel, and Labels.


  The Colissimo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Colissimo''s developer surface includes documentation, support, and 20 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Colissimo API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: colissimo-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 58.5
    developer_ergonomics: 32.0
    discoverability: 71.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/colissimo/colissimo-2026-11-03T124844.png
security:
- kind: domain-security
  name: Colissimo Domain Security
  slug: colissimo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Colissimo Vulnerability Disclosure
  slug: colissimo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: generate-colissimo-shipping-label
  slug: generate-colissimo-shipping-label
  url: https://artifacts.apis.io/colissimo/skills/generate-colissimo-shipping-label.md
slug: colissimo
tags:
- Company
- Shipping
- Logistics
- Parcel
- Labels
- Pickup Points
- France
website: https://www.colissimo.fr
---
