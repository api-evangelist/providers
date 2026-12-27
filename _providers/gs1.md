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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GS1 AISBL''s own live, unauthenticated GS1-Conformant Resolver, implementing the GS1-Conformant Resolver Standard 1.2.0. It takes a GS1 Digital Link URI built from a GS1 identification key and returns '
  name: GS1 Digital Link Resolver (id.gs1.org)
  slug: gs1-digital-link-resolver
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: Endpoints to capture EPCIS events in bulk or individually.
  name: GS1 Capture API
  slug: gs1-capture-api
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: Endpoints to obtain information about the endpoint, such as EPCIS and CBV versions or custom vocabularies.
  name: GS1 Discovery API
  slug: gs1-discovery-api
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: Endpoints that allow you to retrieve EPCIS events as Web resources.
  name: GS1 Events API
  slug: gs1-events-api
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: 'Endpoints to create large named or anonymous queries using the EPCIS Query Language. Named queries have a custom name and are stored until deleted by the user. Anonymous queries are not persisted and '
  name: GS1 Queries API
  slug: gs1-queries-api
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: EPCIS 2.0 supports query subscriptions using Webhooks or Websockets.
  name: GS1 Subscriptions API
  slug: gs1-subscriptions-api
- baseURL: https://id.gs1.org
  baseurl_source: declared
  description: 'Endpoints to browse or retrieve information about EPCIS resources: - events - types of events - electronic product codes - business steps - business locations - read points - dispositions'
  name: GS1 Top Level API
  slug: gs1-top-level-api
artifact_total: 15
collections:
- collection_type: open
  name: EPCIS 2.0 REST Bindings
  slug: open-gs1-epcis-2-0-1
common:
- group: auth
  href: https://artifacts.apis.io/gs1/security/gs1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gs1-domain-security.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/gs1/GS1_DigitalLink_Resolver_CE/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/gs1/capabilities/gs1-capability-edges.yml
  title: GS1 Business Capability Map
  type: CapabilityMap
  url: capabilities/gs1-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gs1/EPCIS/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/gs1/EPCIS/blob/master/CODE_OF_CONDUCT.md
- group: company
  title: ''
  type: Website
  url: https://www.gs1.org/
- group: docs
  title: ''
  type: Documentation
  url: https://ref.gs1.org/
- group: docs
  title: GS1 standards repository — every ratified standard, free PDF, no login
  type: SpecificationsRepository
  url: https://ref.gs1.org/standards/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gs1
- group: design
  title: GS1 Web Vocabulary (JSON-LD and Turtle ontologies)
  type: Vocabulary
  url: https://ref.gs1.org/voc/
- group: other
  title: Global Standards Management Process (GSMP) work groups
  type: Governance
  url: https://www.gs1.org/standards/development-work-groups
- group: other
  title: GS1 General Specifications 26.0.0
  type: Standard
  url: https://ref.gs1.org/standards/genspecs/
- group: other
  title: GS1 Digital Link URI Syntax 1.4.0
  type: Standard
  url: https://ref.gs1.org/standards/digital-link/uri-syntax/
- group: other
  title: Core Business Vocabulary (CBV) 2.0.0
  type: Standard
  url: https://ref.gs1.org/standards/cbv/
- group: other
  title: EANCOM 2022 — GS1 subset of UN/EDIFACT
  type: Standard
  url: https://ref.gs1.org/standards/eancom/
- group: other
  title: GS1 EDI Business Terms 1.0.0
  type: Standard
  url: https://ref.gs1.org/standards/edi-business-terms/
- group: other
  title: GS1 Logistics Interoperability Model 1.1.1
  type: Standard
  url: https://ref.gs1.org/standards/logistics-interoperability/
- group: other
  title: EPC Tag Data Standard (TDS) 2.3.0
  type: Standard
  url: https://ref.gs1.org/standards/tds/
- group: other
  title: GS1 Global Data Model 2.17.0
  type: Standard
  url: https://ref.gs1.org/standards/gdm/
- group: build
  title: GS1 Barcode Syntax Resource (Dictionary, Tests, Engine)
  type: Tools
  url: https://ref.gs1.org/tools/gs1-barcode-syntax-resource/
- group: start
  title: Verified by GS1 — global registry lookup (web UI; APIs sold by Member Organisations)
  type: Registry
  url: https://www.gs1.org/services/verified-by-gs1
- group: start
  title: ''
  type: Industry
  url: https://www.gs1.org/industries/transport-and-logistics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gs1
- group: commercial
  href: https://artifacts.apis.io/gs1/terms/gs1-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gs1-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/gs1/data-license/gs1-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gs1-data-license.yml
created: '2026-07-30'
description: 'GS1 (GS1 AISBL) is the not-for-profit, neutral standards body headquartered at Avenue Louise 523, 1050 Brussels, Belgium, that maintains the identification keys and data standards the rest of the supply chain hangs its transactions on — GTIN, GLN, SSCC, GINC and GSIN, the barcode and EPC/RFID capture standards, EPCIS and the Core Business Vocabulary for supply chain visibility events, GS1 Digital Link, and EANCOM, GS1''s own subset of UN/EDIFACT. GS1 does not run a commercial logistics service; it sits underneath every party in the chain, defining the identifiers a shipper, forwarder, carrier, terminal, customs authority and last-mile network all quote at each other. Its API posture is unusually open for a standards body: the full standards library is downloadable free as PDF from ref.gs1.org with no login, EPCIS 2.0.1 ships a normative OpenAPI 3.0.3 REST binding plus JSON Schema, XSD, WSDL, SHACL and JSON-LD ontologies, and GS1 AISBL itself operates a live, unauthenticated
  GS1-Conformant Resolver at id.gs1.org. What is gated is the other half — issuing GS1 identifiers and querying the Verified by GS1 registry are federated to national GS1 Member Organisations and sold under paid membership or a commercial API subscription, not offered self-serve by the Global Office.'
image: https://ref.gs1.org/favicon-196x196.png
json_schemas:
- name: Gs1 Epcis Json
  property_count: 1
  slug: gs1-epcis-json
- name: EPCIS Query Schema
  property_count: 61
  slug: gs1-epcis-query
- name: Gs1 Resolver Description File
  property_count: 10
  slug: gs1-resolver-description-file
- name: JSON schema for linksets as defined in RFC 9264
  property_count: 1
  slug: gs1-resolver-linkset
jsonld:
- class_count: 3
  name: Gs1 Resolver Linkset Context
  property_count: 7
  slug: gs1-resolver-linkset-context
layout: provider
modified: '2026-07-30'
name: GS1
nav: Providers
network: true
overview: 'GS1 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Capture API, Discovery API, Events API, and 4 more. Tagged areas include Logistics, Supply Chain, Belgium, Standards, and Track and Trace.


  The GS1 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GS1''s developer surface includes documentation, tooling, and 23 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GS1 API Rules
  rule_count: 44
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 8
  slug: gs1-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 56.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 25.9
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gs1/gs1-2026-08-07T165851.png
security:
- kind: domain-security
  name: GS1 Domain Security
  slug: gs1-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: gs1
tags:
- Logistics
- Supply Chain
- Belgium
- Standards
- Track and Trace
- Traceability
- Identifiers
- Barcodes
- Freight Forwarding
- Retail
website: https://www.gs1.org/
---
