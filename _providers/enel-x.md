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
  href: https://artifacts.apis.io/enel-x/security/enel-x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enel-x-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enelx.com
- group: other
  title: ''
  type: Corporate
  url: https://corporate.enelx.com
- group: other
  title: ''
  type: EnelXWay
  url: https://evcharging.enelx.com
- group: other
  title: ''
  type: EMobility
  url: https://www.mobility.enelx.com
- group: other
  title: ''
  type: VPPConnect
  url: https://www.enelx.com/au/en/demand-response/vpp-connect
- group: other
  title: ''
  type: VPPConnectNorthAmerica
  url: https://www.enelnorthamerica.com/solutions/energy-solutions/vpp-connect
- group: operate
  title: ''
  type: SupportHub
  url: https://support-emobility.enelx.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.enel.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Enelx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enelx
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/EnelXGlobal
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/EnelX
created: '2026-05-25'
description: Enel X is the advanced-energy-services business line of the Enel Group, an Italian multinational utility headquartered in Rome. Enel X delivers smart energy products and services across electrification, e-mobility, demand response, virtual power plants, and distributed energy resource (DER) management for residential, commercial, industrial, public-sector, and utility customers. Its principal offerings include the Enel X Way app and network for electric-vehicle charging (the consolidated successor to JuicePass and JuiceNet), the JuiceBox and JuicePedestal hardware lines, the JuiceNet Utility Edition managed-charging platform, the DER.OS / DER optimization software (now run as Calibrant Energy in North America after Enel's 2023 divestiture of its North American demand-response business), Enel X Flex flexibility management software, and VPP Connect, a set of API endpoints that lets third-party DER operators — OEMs, automation providers, and equipment manufacturers — aggregate
  EV chargers, batteries, HVAC systems, heat pumps, and other controllable assets into Enel's virtual power plant and earn revenue from demand-response and grid-services programs via either the open Automated Demand Response (oADR) protocol or a custom Enel API. Enel X exposes additional non-public surfaces — including the emobility.enelx.com OAuth/charging endpoints used by the Enel X Way mobile apps — but does not publish OpenAPI specifications, SDKs, or a developer portal; VPP Connect documentation is delivered under partnership agreement after a guided onboarding process. The official Enelx GitHub organization has effectively no public engineering presence, and the legacy JuiceNet public API has been deprecated as part of the platform migration to Enel X Way.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enel-x.png
layout: provider
modified: '2026-05-25'
name: Enel X
nav: Providers
network: true
overview: 'Enel X is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Smart Energy, Distributed Energy Resources, DER Management, and Virtual Power Plant.


  Enel X''s developer surface includes GitHub presence, YouTube channel, and 11 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enel-x/enel-x-2026-06-20T180700.png
security:
- kind: domain-security
  name: Enel X Domain Security
  slug: enel-x-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enel-x
tags:
- Energy
- Smart Energy
- Distributed Energy Resources
- DER Management
- Virtual Power Plant
- Demand Response
- Flexibility
- Grid Services
- EV Charging
- Electrification
- E-Mobility
- Juice Box
- Juice Net
- Enel X Way
- VPP Connect
- oADR
- OpenADR
- Battery Storage
- Heat Pumps
- HVAC
- Sustainable Mobility
- Utility
- Enel Group
website: https://www.enelx.com
---
