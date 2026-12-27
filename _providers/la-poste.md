---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: La Poste Agentic Access
  operation_count: 12
  slug: la-poste-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- description: Validates, standardises, and enriches postal addresses for users, customers, or prospects in France. Returns CEDEX-normalised address data including street, locality, postcode, and geocoordinates.
  name: La Poste ControlAdresse API
  slug: la-poste-controladresse-api
- description: Returns GPS coordinates for a given French postal address. Enables rapid and simple address geocoding integrated via the Okapi platform.
  name: La Poste Geolocalisation API
  slug: la-poste-geolocalisation-api
- description: Reverse-geocoding API that identifies the five closest French addresses from a given geographic point within a configurable radius.
  name: La Poste Geolocalisation Inversee API
  slug: la-poste-geolocalisation-inversee-api
- description: API for ordering online registered letters (LReL) — La Poste prints, envelopes, franks and distributes the physical letter on behalf of the requester. Uses OAuth2 authentication. Accessible via the Ok
  name: La Poste LReL (Lettre Recommandee en Ligne) API
  slug: la-poste-lrel-lettre-recommandee-en-ligne-api
- description: Enables business applications to send certified documents directly to a recipient's Digiposte digital safe and retrieve authenticated documents with probative value from Digiposte users (v3). Uses OAu
  name: La Poste Digiposte API
  slug: la-poste-digiposte-api
- description: Open data portal powered by OpenDataSoft exposing 18+ datasets including postal office locations, street mailbox listings, postal codes (HEXASMAL), business registrations (SIRENE), and postal tariff t
  name: La Poste dataNOVA Open Data API
  slug: la-poste-datanova-open-data-api
- baseURL: https://api.laposte.fr
  baseurl_source: declared
  description: 'The SlsInternalService : Services destinés aux applications internes API from La Poste — 3 operation(s) for slsinternalservice : services destinés aux applications internes.'
  name: 'La Poste SlsInternalService : Services destinés aux applications internes API'
  phrasing_intents:
  - id: checkInfoPlanPickup_1
    intent: Check a parcel's mailbox pickup plan
    question: Can I check whether a parcel is planned for mailbox pickup?
  - id: getListMailBoxPickingDates
    intent: List mailbox pickup dates for a sender
    question: Which mailbox pickup dates are available for a sender?
  - id: planPickup_1
    intent: Plan a parcel for mailbox pickup
    question: How do I schedule a parcel for pickup from a mailbox?
  phrasing_ops: 3
  slug: la-poste-slsinternalservice-services-destin-s-aux-applications-internes-api
- baseURL: https://api.laposte.fr
  baseurl_source: declared
  description: 'The SlsServiceWS : documentation API from La Poste — 9 operation(s) for slsservicews : documentation.'
  name: 'La Poste SlsServiceWS : documentation API'
  phrasing_intents:
  - id: checkGenerateLabel_1
    intent: Check label data without generating a label
    question: Can I validate a shipment's address and options before printing a label?
  - id: generateLabel_1
    intent: Create a Colissimo shipment and print its label
    question: How do I create a Colissimo shipment and print its label in one call?
  - id: generateCN23_1
    intent: Generate a customs CN23 form
    question: How do I generate the customs CN23 form for an international shipment?
  - id: getListMailBoxPickingDates_2
    intent: Check mailbox pick-up eligibility for a return
    question: Is a return address eligible for mailbox pick-up tomorrow?
  - id: getLabel_1
    intent: Get a Colissimo label for a parcel
    question: Can I reprint a Colissimo label for a parcel I already shipped?
  - id: generateBordereauByParcelsNumbers_1
    intent: Generate a bordereau for several parcels
    question: How do I batch a bordereau for several parcels from one account?
  - id: generateToken_1
    intent: Generate a token for reprinting return labels
    question: How do I secure a return label so it can be reprinted at a post office?
  - id: getProductInter_1
    intent: List return options for an international shipment
    question: What return options are available for an international parcel to a given country?
  phrasing_ops: 9
  slug: la-poste-slsservicews-documentation-api
artifact_total: 106
collections:
- collection_type: open
  name: 'La Poste SlsInternalService : Services destinés aux applications internes API'
  slug: open-la-poste-slsinternalservice-services-destin-s-aux-applications-internes-api
- collection_type: open
  name: 'La Poste SlsInternalService : Services destinés aux applications internes SlsServiceWS : documentation API'
  slug: open-la-poste-slsservicews-documentation-api
common:
- group: commercial
  href: https://artifacts.apis.io/la-poste/plans/colissimo-plans.yml
  title: ''
  type: Plans
  url: plans/colissimo-plans.yml
- group: operate
  href: https://artifacts.apis.io/la-poste/rate-limits/colissimo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/colissimo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/la-poste/finops/la-poste-finops.yml
  title: ''
  type: FinOps
  url: finops/la-poste-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.laposte.fr/
- group: other
  href: https://artifacts.apis.io/la-poste/capabilities/la-poste-capability-edges.yml
  title: La Poste Business Capability Map
  type: CapabilityMap
  url: capabilities/la-poste-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/la-poste/agentic-access/la-poste-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/la-poste-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/la-poste/security/la-poste-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/la-poste-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/la-poste/security/la-poste-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-poste-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.laposte.fr/
- group: operate
  title: ''
  type: APIStatusPage
  url: https://developer.laposte.fr/status/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.laposte.fr/
- group: auth
  title: ''
  type: Authentication
  url: https://faq.developer.laposte.fr/kb/fr/souscrire-a-une-api-347839
- group: operate
  title: ''
  type: FAQ
  url: https://faq.developer.laposte.fr/
- group: start
  title: ''
  type: GettingStarted
  url: https://faq.developer.laposte.fr/
- group: build
  title: ''
  type: CLI
  url: https://github.com/DeveloperLaPoste/okapi-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/DeveloperLaPoste/okapi-sdk-js
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeveloperLaPoste
created: '2026-06-13'
description: La Poste is the French national postal service, offering a developer platform called Okapi that exposes REST APIs for parcel tracking, address validation, geolocation, registered letter ordering, certified document exchange (Digiposte), and open data access (dataNOVA). APIs require an X-Okapi-Key obtained by registering a free developer account.
examples:
- key_count: 4
  name: Check Generate Label Request
  slug: check-generate-label-request
- key_count: 4
  name: Generate Label Request
  slug: generate-label-request
- key_count: 7
  name: Generate Label Response
  slug: generate-label-response
- key_count: 6
  name: Plan Pickup Request
  slug: plan-pickup-request
finops:
- has_sources: false
  method: generated
  name: La Poste Finops
  primary_unit: ''
  service_category: ''
  slug: la-poste-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/la-poste.png
json_schemas:
- name: ActivationDataFlavor
  property_count: 2
  slug: activationdataflavor
- name: Address
  property_count: 18
  slug: address
- name: Addressee
  property_count: 5
  slug: addressee
- name: AddressPCH
  property_count: 7
  slug: addresspch
- name: AddressPickupLocation
  property_count: 8
  slug: addresspickuplocation
- name: Article
  property_count: 12
  slug: article
- name: BelgiumLabel
  property_count: 4
  slug: belgiumlabel
- name: Category
  property_count: 1
  slug: category
- name: CheckGenerateLabelRequest
  property_count: 6
  slug: checkgeneratelabelrequest
- name: CheckInfoPlanPickupInternalRequest
  property_count: 3
  slug: checkinfoplanpickupinternalrequest
- name: CheckInfoPlanPickupResponse
  property_count: 2
  slug: checkinfoplanpickupresponse
- name: CodeVAS
  property_count: 4
  slug: codevas
- name: CommandInfo
  property_count: 2
  slug: commandinfo
- name: CommandMap
  property_count: 1
  slug: commandmap
- name: Contents
  property_count: 4
  slug: contents
- name: CustomizationField
  property_count: 5
  slug: customizationfield
- name: CustomizationFields
  property_count: 2
  slug: customizationfields
- name: CustomizationTemplate
  property_count: 2
  slug: customizationtemplate
- name: CustomsDeclarations
  property_count: 12
  slug: customsdeclarations
- name: DataHandler
  property_count: 10
  slug: datahandler
- name: DataSource
  property_count: 4
  slug: datasource
- name: ElementVisual
  property_count: 3
  slug: elementvisual
- name: EntityTag
  property_count: 2
  slug: entitytag
- name: Field
  property_count: 2
  slug: field
- name: Fields
  property_count: 2
  slug: fields
- name: GenerateBordereauByParcelsNumbersRequest
  property_count: 4
  slug: generatebordereaubyparcelsnumbersrequest
- name: generateBordereauParcelNumberList
  property_count: 1
  slug: generatebordereauparcelnumberlist
- name: GenerateCN23Request
  property_count: 4
  slug: generatecn23request
- name: GenerateLabelRequest
  property_count: 6
  slug: generatelabelrequest
- name: GenerateLabelRequestV3
  property_count: 6
  slug: generatelabelrequestv3
- name: GenerateLabelRequestV31
  property_count: 6
  slug: generatelabelrequestv31
- name: GenerateLabelV2Response
  property_count: 3
  slug: generatelabelv2response
- name: GetLabelInternalRequest
  property_count: 4
  slug: getlabelinternalrequest
- name: GetLabelRequest
  property_count: 2
  slug: getlabelrequest
- name: GetListMailBoxPickingDatesResponse
  property_count: 4
  slug: getlistmailboxpickingdatesresponse
- name: GetListMailBoxPickingDatesRetourRequest
  property_count: 3
  slug: getlistmailboxpickingdatesretourrequest
- name: GetListMailBoxPickingDatesSender
  property_count: 7
  slug: getlistmailboxpickingdatessender
- name: GetProductInterRequest
  property_count: 9
  slug: getproductinterrequest
- name: GetProductInterResponse
  property_count: 4
  slug: getproductinterresponse
- name: LabelV2Response
  property_count: 6
  slug: labelv2response
- name: Letter
  property_count: 6
  slug: letter
- name: LetterRequestV31
  property_count: 6
  slug: letterrequestv31
- name: Link
  property_count: 7
  slug: link
- name: ListMailBoxPickingDatesRetourOnlineResponse
  property_count: 4
  slug: listmailboxpickingdatesretouronlineresponse
- name: MediaType
  property_count: 5
  slug: mediatype
- name: Message
  property_count: 3
  slug: message
- name: MessageRest
  property_count: 4
  slug: messagerest
- name: MultivaluedMapStringObject
  property_count: 1
  slug: multivaluedmapstringobject
- name: MultivaluedMapStringString
  property_count: 1
  slug: multivaluedmapstringstring
- name: NewCookie
  property_count: 11
  slug: newcookie
- name: Original
  property_count: 4
  slug: original
- name: OutputFormat
  property_count: 6
  slug: outputformat
- name: ParcelRequestV2
  property_count: 15
  slug: parcelrequestv2
- name: ParcelRequestV31
  property_count: 19
  slug: parcelrequestv31
- name: PickupLocation
  property_count: 10
  slug: pickuplocation
- name: PlanPickupRequest
  property_count: 5
  slug: planpickuprequest
- name: PlanPickupResponse
  property_count: 1
  slug: planpickupresponse
- name: PlanPickupSender
  property_count: 12
  slug: planpickupsender
- name: ReplacementValue
  property_count: 4
  slug: replacementvalue
- name: Response
  property_count: 17
  slug: response
- name: ReturnAddressBelgium
  property_count: 3
  slug: returnaddressbelgium
- name: Routing
  property_count: 29
  slug: routing
- name: Sender
  property_count: 2
  slug: sender
- name: Service
  property_count: 13
  slug: service
- name: Site
  property_count: 4
  slug: site
- name: StatusType
  property_count: 3
  slug: statustype
- name: SwissLabel
  property_count: 4
  slug: swisslabel
- name: UriBuilder
  property_count: 0
  slug: uribuilder
- name: XmlV2Response
  property_count: 20
  slug: xmlv2response
- name: ZoneCABRoutage
  property_count: 2
  slug: zonecabroutage
- name: ZoneInfosRoutage
  property_count: 14
  slug: zoneinfosroutage
- name: ZoneRouting
  property_count: 2
  slug: zonerouting
jsonld:
- class_count: 45
  name: context Context
  property_count: 9
  slug: context
layout: provider
modified: '2026-06-13'
name: La Poste
nav: Providers
network: true
overview: 'La Poste publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including SlsInternalService : Services destinés aux applications internes API, SlsServiceWS : documentation API, and 6 more. Tagged areas include Postal, Parcel Tracking, Address Validation, Geolocation, and Shipping.


  The La Poste catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  La Poste''s developer surface includes developer portal, authentication, FAQ, getting-started guide, CLI, and 12 more developer resources.'
plans:
- name: Colissimo Plans
  plan_count: 1
  slug: colissimo-plans
- name: Controladresse Plans
  plan_count: 2
  slug: controladresse-plans
- name: Datanova Plans
  plan_count: 1
  slug: datanova-plans
- name: Digiposte Plans
  plan_count: 1
  slug: digiposte-plans
- name: Geolocalisation Plans
  plan_count: 2
  slug: geolocalisation-plans
- name: Lrel Plans
  plan_count: 1
  slug: lrel-plans
- name: Suivi Plans
  plan_count: 2
  slug: suivi-plans
random_paper: 5
rate_limits:
- limit_count: 0
  name: Colissimo Rate Limits
  slug: colissimo-rate-limits
- limit_count: 1
  name: Controladresse Rate Limits
  slug: controladresse-rate-limits
- limit_count: 0
  name: Datanova Rate Limits
  slug: datanova-rate-limits
- limit_count: 1
  name: Digiposte Rate Limits
  slug: digiposte-rate-limits
- limit_count: 1
  name: Geolocalisation Rate Limits
  slug: geolocalisation-rate-limits
- limit_count: 1
  name: Lrel Rate Limits
  slug: lrel-rate-limits
- limit_count: 1
  name: Suivi Rate Limits
  slug: suivi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: La Poste — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: la-poste-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 13.3
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 45.6
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/la-poste/la-poste-2026-06-20T184234.png
security:
- kind: domain-security
  name: La Poste Domain Security
  slug: la-poste-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: La Poste Vulnerability Disclosure
  slug: la-poste-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: la-poste
tags:
- Postal
- Parcel Tracking
- Address Validation
- Geolocation
- Shipping
- Open Data
- France
website: https://www.laposte.fr/
---
