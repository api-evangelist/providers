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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for the AEBDelivery
  name: AEB Delivery API
  slug: aeb-aeb-delivery-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: API for the billing of services
  name: AEB Billing API
  slug: aeb-billing-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: REST API for billing scenarios
  name: AEB Billing Scenario API
  slug: aeb-billingscenario-api
- baseURL: https://rz3.aeb.de/test2broker/rest
  baseurl_source: contract
  description: Business facade for auditing of BrokerInstructions.
  name: AEB BIS Audit BF Bean API
  slug: aeb-bisauditbfbean-api
- baseURL: https://rz3.aeb.de/test2broker/rest
  baseurl_source: contract
  description: Business facade for handling BrokerInstructions.
  name: AEB BISBF Bean API
  slug: aeb-bisbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: The API for BSM Carrier operations
  name: AEB BSM Carrier API
  slug: aeb-bsm-carrier-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for BSM International Customs operations
  name: AEB BSM International Customs API
  slug: aeb-bsm-international-customs-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for synchronizing data asynchronous from an engine to a client system
  name: AEB BSM Sync API
  slug: aeb-bsm-sync-api
- baseURL: https://rz3.aeb.de/demo1routing/rest
  baseurl_source: contract
  description: Rest API for carriers
  name: AEB Carrier API
  slug: aeb-carrier-api
- baseURL: https://rz3.aeb.de/demo1cai/rest
  baseurl_source: contract
  description: Rest API for carrier definitions
  name: AEB Carrier Definition API
  slug: aeb-carrierdefinition-api
- baseURL: https://rz3.aeb.de/demo1cai/rest
  baseurl_source: contract
  description: Rest API for carrier descriptions
  name: AEB Carrier Description API
  slug: aeb-carrierdescription-api
- baseURL: https://xnsg.dc.aeb.com/demo1ces/rest
  baseurl_source: contract
  description: Carrier event service related business facade methods. Supports methods for shipments, events and configuration.
  name: AEB Carrier Event Service BF Bean API
  slug: aeb-carriereventservicebfbean-api
- baseURL: https://rz3.aeb.de/demo1cai/rest
  baseurl_source: contract
  description: Rest API for carrier setups
  name: AEB Carrier Setup API
  slug: aeb-carriersetup-api
- baseURL: https://rz3.aeb.de/test2cl/rest
  baseurl_source: contract
  description: API for classification proposals.
  name: AEB Classification Proposal BF Bean API
  slug: aeb-classificationproposalbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Rest API for companies
  name: AEB Companies API
  slug: aeb-companies-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: API for the compliance foundation.
  name: AEB Compliance Foundation API
  slug: aeb-compliance-foundation-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: API for restricted party list screening
  name: AEB Compliance Screening API
  slug: aeb-compliance-screening-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: Get URLs to various parts of the Compliance Screening application.
  name: AEB Compliance Screening Applications API
  slug: aeb-compliance-screening-applications-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: Internal API for compliance screening
  name: AEB Compliance Screening Internal API
  slug: aeb-compliance-screening-internal-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Consignment profiles API
  name: AEB Consignment profiles API
  slug: aeb-consignment-profiles-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for the XNSGFoundation
  name: AEB Core BF Bean API
  slug: aeb-corebfbean-api
- baseURL: https://rz3.aeb.de/test2cim/rest
  baseurl_source: contract
  description: REST endpoint for Customs Inventory Management
  name: AEB Customs Inventory Management API
  slug: aeb-customs-inventory-management-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: API providing services around customs content (nomenclatures, export control lists).
  name: AEB Customs Content Service BF API
  slug: aeb-customscontentservicebf-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Business facade for transit processes
  name: AEB Customs Transit BF Bean API
  slug: aeb-customstransitbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: DataFeedBFBean
  name: AEB Data Feed BF Bean API
  slug: aeb-datafeedbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: The API with all about declaration of origin
  name: AEB Declaration of Origin API
  slug: aeb-declaration-of-origin-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Document extractions API
  name: AEB Document extractions API
  slug: aeb-document-extractions-api
- baseURL: https://rz3.aeb.de/demo1docs/rest
  baseurl_source: contract
  description: REST API for the Document Service
  name: AEB Document Service API
  slug: aeb-documentservice-api
- baseURL: https://rz3.aeb.de/demo1docs/rest
  baseurl_source: contract
  description: REST API for the Document Service master data maintenance
  name: AEB Document Service Master Data API
  slug: aeb-documentservice-masterdata-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for export control
  name: AEB Export Control API
  slug: aeb-export-control-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: Get URLs to various parts of the Export Controls application.
  name: AEB Export Control Applications API
  slug: aeb-export-control-applications-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: Internal API for export control
  name: AEB Export Control Internal API
  slug: aeb-export-control-internal-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for sending telemetry data from a third party system.
  name: AEB External Telemetry BF Bean API
  slug: aeb-externaltelemetrybfbean-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Interface overview for Finance data API for Switzerland
  name: AEB Finance Data CHBF Bean API
  slug: aeb-financedatachbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Business facade for the XNSGFoundation UI API
  name: AEB Foundation AF Bean API
  slug: aeb-foundationafbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: REST endpoint for FoundationBF
  name: AEB Foundation BF Bean API
  slug: aeb-foundationbfbean-api
- baseURL: https://rz3.aeb.de/test2cl/rest
  baseurl_source: contract
  description: API for the foreign trade material classification (version 2.0)
  name: AEB FT Material Classification20 BF Bean API
  slug: aeb-ftmaterialclassification20bfbean-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: API to open views that support this generic interface.
  name: AEB Generic AF Bean API
  slug: aeb-genericafbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Interface overview for Customs Management
  name: AEB International Customs API
  slug: aeb-international-customs-api-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Application facades for Customs Management
  name: AEB International Customs AF Bean API
  slug: aeb-internationalcustomsafbean-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: Interface overview for Customs Management
  name: AEB International Customs BF Bean API
  slug: aeb-internationalcustomsbfbean-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: API for handling external invoices
  name: AEB Invoices API
  slug: aeb-invoices-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: API for License Management
  name: AEB License Management API
  slug: aeb-license-management-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Business facade for LIS, version 2.0
  name: AEB LISBF20 Bean API
  slug: aeb-lisbf20bean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Authentication handler for the XNSGFoundation
  name: AEB Logon API
  slug: aeb-logon-api
- baseURL: https://rz3.aeb.de/test2cl/rest
  baseurl_source: contract
  description: API for maintaining and requesting classification master data.
  name: AEB Material BF Bean API
  slug: aeb-materialbfbean-api
- baseURL: https://rz3.aeb.de/test2cl/rest
  baseurl_source: contract
  description: API for requesting settings regarding materials.
  name: AEB Material Configuration BF Bean API
  slug: aeb-materialconfigurationbfbean-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: The API with all about Origin and Preferences
  name: AEB O&P API
  slug: aeb-o-p-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: The API with all about Origin and Preferences UIs
  name: AEB O&P UI API
  slug: aeb-o-p-ui-api
- baseURL: https://xnsg.dc.aeb.com/demo1ces/rest
  baseurl_source: contract
  description: PushApi for carrier events.
  name: AEB Push API Rest Endpoint API
  slug: aeb-pushapirestendpoint-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: API for handling rates
  name: AEB Rates API
  slug: aeb-rates-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Remote Administration tools use this methods. The main player are the Identity Access Manager (IAM) and the Installation Repository (IR).
  name: AEB Remote Admin BF Bean API
  slug: aeb-remoteadminbfbean-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: API for Risk Assessment
  name: AEB Risk Assessment API
  slug: aeb-risk-assessment-api
- baseURL: https://rz3.aeb.de/test4ce/rest
  baseurl_source: contract
  description: Get URLs to various parts of the Risk Assessment application.
  name: AEB Risk Assessment Applications API
  slug: aeb-risk-assessment-applications-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for the handling of routing tasks
  name: AEB Routing API
  slug: aeb-routing-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: All SAP® specific APIs to interact with the BSM.
  name: AEB SAP® API
  slug: aeb-sap-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: REST API for services
  name: AEB Service API
  slug: aeb-service-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: REST API for settlements
  name: AEB Settlement API
  slug: aeb-settlement-api
- baseURL: https://rz3.aeb.de/demo1billing/rest
  baseurl_source: contract
  description: REST API for settlementitems
  name: AEB Settlement Item API
  slug: aeb-settlementitem-api
- baseURL: https://rz3.aeb.de/demo1cai/rest
  baseurl_source: contract
  description: Rest API to get shipment objectives
  name: AEB Shipment Objectives API
  slug: aeb-shipmentobjectives-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for the CarrierEngine service
  name: AEB Shipping API
  slug: aeb-shipping-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: API for synchronizing data asynchronous from an engine to a client system.
  name: AEB Sync BF Bean API
  slug: aeb-syncbfbean-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: API for the tariff content solution (version 2.0).
  name: AEB Tariff Content20 BF Bean API
  slug: aeb-tariffcontent20bfbean-api
- baseURL: https://rz3.aeb.de/test2ici/rest
  baseurl_source: declared
  description: API for fee calculation using the tariff content solution
  name: AEB Tariff Content Fee Calculation BF Bean API
  slug: aeb-tariffcontentfeecalculationbfbean-api
- baseURL: https://rz3.aeb.de/demo1cai/rest
  baseurl_source: contract
  description: Rest API for terms of deliveries
  name: AEB Terms Of Delivery API
  slug: aeb-termsofdelivery-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: Connection handler for the Workstation Service Agent
  name: AEB Workstation Service Agent API
  slug: aeb-workstationserviceagent-api
- baseURL: https://rz3.aeb.de/test2bsm/rest
  baseurl_source: contract
  description: All Haufe x360 specific APIs to interact with the BSM.
  name: AEB X360 API
  slug: aeb-x360-api
artifact_total: 80
collections:
- collection_type: open
  name: BSM (TEST2) HTTP API
  slug: open-aeb-bsm
- collection_type: open
  name: Carrier Connect HTTP API
  slug: open-aeb-carrier-connect
- collection_type: open
  name: Carrier Event Service HTTP API
  slug: open-aeb-carrier-event-service
- collection_type: open
  name: Carrier Select HTTP API
  slug: open-aeb-carrier-select
- collection_type: open
  name: Customs Broker Portal HTTP API
  slug: open-aeb-customs-broker-portal
- collection_type: open
  name: Customs Inventory Management HTTP API
  slug: open-aeb-customs-inventory-management
- collection_type: open
  name: Customs Management HTTP API
  slug: open-aeb-customs-management
- collection_type: open
  name: Document Service (DEMO1) HTTP API
  slug: open-aeb-document-service
- collection_type: open
  name: Logistics Cost Management HTTP API
  slug: open-aeb-logistics-cost-management
- collection_type: open
  name: Product Classification HTTP API
  slug: open-aeb-product-classification
- collection_type: open
  name: Trade Compliance Management HTTP API
  slug: open-aeb-trade-compliance-management
common:
- group: auth
  href: https://artifacts.apis.io/aeb/security/aeb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeb-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aeb/capabilities/aeb-capability-edges.yml
  title: AEB Business Capability Map
  type: CapabilityMap
  url: capabilities/aeb-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AEB-labs/docs-trade-compliance/issues
- group: company
  title: ''
  type: Website
  url: https://www.aeb.com/
- group: docs
  title: API Customs
  type: Documentation
  url: https://customsmanagement.docs.developers.aeb.com/
- group: docs
  title: API Trade Compliance
  type: Documentation
  url: https://trade-compliance.docs.developers.aeb.com/
- group: docs
  title: API Logistics
  type: Documentation
  url: https://transport-freight-management.docs.developers.aeb.com/
- group: docs
  title: API Add-ons for SAP
  type: Documentation
  url: https://sap-plugins.docs.developers.aeb.com/
- group: start
  title: ''
  type: SupportPortal
  url: https://service.aeb.com/hc/en-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://customsmanagement.docs.developers.aeb.com/changelog
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.aeb.com/en/trust-center/index.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AEB-labs
- group: company
  title: ''
  type: Blog
  url: https://www.aeb.com/en/magazine/index.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aeb.com/en/carrier-connect/carrier-connect-api.php
- group: build
  title: ''
  type: Integrations
  url: https://www.aeb.com/en/carrier-connect/all-transport-service-providers-carriers.php
- group: other
  title: SOAP business facade overview
  type: SOAP
  url: https://customsmanagement.docs.developers.aeb.com/page/soap-api
created: '2026-07-30'
description: 'AEB SE is a German supply chain and global trade software company, headquartered in Stuttgart and 100% employee-owned, whose platform is used by 7,300+ companies for customs filing, trade compliance, multi-carrier shipping, transport and freight cost management, and warehouse management. In the logistics chain AEB sits at the intermediation layer of customs and trade tech: it is the certified filer between the shipper or forwarder and the customs authority (German ATLAS, EU AES/NCTS/ICS, EMCS, Intrastat, UK CHIEF), and the multi-carrier abstraction between the shipper and 300+ carriers, generating the carrier EDI so the customer never has to. Its API posture is unusually open for this tier: four public ReadMe developer hubs (Customs, Trade Compliance, Transport & Freight Management, SAP add-ons) publish machine-readable OpenAPI 3.0.1 for every product, served live and unauthenticated from AEB''s own test and demo instances, with shared try-it credentials in the docs. But the
  contract is entirely proprietary — a REST-over-RPC business-facade shape unique to AEB, with a legacy SOAP business facade still exposed beside it — and production access requires registering with AEB and licensing the products, so it is a documented, quotable, contract-gated API rather than a self-serve one.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aeb.png
layout: provider
modified: '2026-09-16'
name: AEB
nav: Providers
network: true
overview: 'AEB publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 67 APIs, including Delivery API, Billing API, Billing Scenario API, and 64 more. Tagged areas include Logistics, Supply Chain, Germany, Customs, and Trade Compliance.


  The AEB catalog on APIs.io includes 1 Spectral governance ruleset.


  AEB''s developer surface includes documentation, changelog, engineering blog, pricing, and 12 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: AEB API Rules
  rule_count: 54
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 21
  slug: aeb-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 33.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 54.5
    developer_ergonomics: 30.2
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 32.8
      total: 67
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/aeb/aeb-2026-08-07T160936.png
security:
- kind: domain-security
  name: AEB Domain Security
  slug: aeb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aeb
tags:
- Logistics
- Supply Chain
- Germany
- Customs
- Trade Compliance
- Freight Forwarding
- Multi-Carrier Shipping
- Parcel
- Track and Trace
- Export Control
- Sanctions Screening
- Warehouse Management
- Transportation Management
- SAP
website: https://www.aeb.com/
---
