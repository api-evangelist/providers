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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cargo-one/security/cargo-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargo-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cargo.one
- group: other
  title: ''
  type: Forwarders
  url: https://www.cargo.one/forwarders
- group: other
  title: ''
  type: Carriers
  url: https://www.cargo.one/carriers
- group: build
  title: ''
  type: APIAndTMSIntegration
  url: https://www.cargo.one/forwarders/solutions/api-tms-integration
- group: build
  title: ''
  type: TMSIntegrationProduct
  url: https://www.cargo.one/products/tms-integration
- group: company
  title: ''
  type: Blog
  url: https://www.cargo.one/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cargo.one
- group: company
  title: ''
  type: Careers
  url: https://www.cargo.one/careers
- group: start
  title: ''
  type: Demo
  url: https://www.cargo.one/demo
- group: operate
  title: ''
  type: Support
  url: mailto:support@cargo.one
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cargo-one
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargoone/
created: '2026-05-25'
description: cargo.one is a Berlin-headquartered digital freight platform that operates as an AI-native operating system for air and ocean freight logistics. The platform unifies freight forwarder operations by centralizing rates, partners, and systems on a single end-to-end surface shared between human teams and AI agents. For freight forwarders, cargo.one provides air e-booking with 76+ integrated airlines (300+ total network), ocean freight rate management with 10+ liner integrations, multimodal quoting across air, ocean, road, and local charges, a Rate Management System for buy/sell/internal rates, a branded 24/7 self-service Customer Portal, analytics dashboards, a 24/7 Global Network for cross-timezone quoting, and an API Suite with native TMS integrations for CargoWise, Cargospot, and Descartes. For carriers, cargo.one delivers a market-intelligence and customer-access platform spanning the end-to-end commercial cycle. AI workflows are offered in three deployment modes — Co-pilot
  (approval-based), Supervised (autonomous with escalation), and Autonomous — covering rate management, rate procurement, quoting, booking, and customer support automation, backed by retrieval-augmented generation and a cargo.one MCP Server for custom solutions. Notable customers include Lufthansa Cargo, Kuehne+Nagel, DSV, Maersk, CMA CGM, Hellmann, and Rhenus Logistics. cargo.one's API and TMS integrations are partner / enterprise offerings — there is no public self-serve OpenAPI specification, developer sandbox, or open-source SDK published outside of customer onboarding.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cargo-one.png
layout: provider
modified: '2026-05-25'
name: cargo.one
nav: Providers
network: true
overview: 'cargo.one is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Air Freight, Ocean Freight, Logistics, Freight Forwarding, and Cargo Booking.


  cargo.one''s developer surface includes engineering blog, support, GitHub presence, and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 17.9
      score: 3.3
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cargo-one/cargo-one-2026-06-20T174001.png
security:
- kind: domain-security
  name: cargo.one Domain Security
  slug: cargo-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cargo-one
tags:
- Air Freight
- Ocean Freight
- Logistics
- Freight Forwarding
- Cargo Booking
- Multi-Modal
- Rate Management
- TMS Integration
- CargoWise
- Descartes
- Cargospot
- AI Agents
- MCP
- Berlin
- Freight
website: https://www.cargo.one
---
