---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: other
  title: ''
  type: Leadership
  url: https://apptronik.com/company/leadership
- group: design
  href: https://artifacts.apis.io/apptronik/json-ld/apptronik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apptronik-context.jsonld
- group: design
  href: https://artifacts.apis.io/apptronik/vocabulary/apptronik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apptronik-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/apptronik/hosts/apptronik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apptronik-hosts.yml
- group: other
  href: https://artifacts.apis.io/apptronik/vendors/apptronik-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apptronik-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apptronik.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apptronik.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.apptronik.com/
- group: auth
  href: https://artifacts.apis.io/apptronik/security/apptronik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptronik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apptronik.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apptronik
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apptronik-inc.
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/apptronik
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Apptronik
coverage:
  checked: '2026-12-07'
  detail: The provider's website and developer portal contain no public machine‑readable API specifications such as OpenAPI, AsyncAPI, GraphQL or gRPC files.
  evidence:
  - status: 200
    url: https://apptronik.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-24'
description: Apptronik is an Austin, Texas-based humanoid robotics company founded in 2016 as a spinout from the Human Centered Robotics Lab at the University of Texas at Austin. Co-founded by Jeff Cardenas (CEO), Dr. Nick Paine (CTO), and Dr. Luis Sentis (scientific advisor), the company designs and manufactures Apollo, a general-purpose humanoid robot standing 5'8", weighing 160 lbs, capable of lifting 55 lbs, and running for roughly 4 hours on a swappable battery. Apollo targets warehouse, manufacturing, and logistics applications including trailer unloading, case picking, palletization, machine tending, and workcell delivery. Apptronik has commercial pilot programs and partnerships with Mercedes-Benz (automotive manufacturing logistics), GXO Logistics (multi-phase R&D in U.S. distribution centers), Jabil (supply-chain partner helping scale production and an internal Apollo deployment), and Google DeepMind (Apollo integrates Gemini Robotics vision-language-action models). The company
  previously built NASA's Valkyrie humanoid and ten-plus other research robots. As of February 2026 Apptronik had raised more than $935M (including a $520M Series A-X extension) at a reported $5B valuation, with investors including B Capital, Google, and Mercedes-Benz. The company sells/leases Apollo to enterprise customers via a direct contact-sales motion and ships a proprietary "point-and-click" control suite for deploying solutions; there is no public developer portal, no published REST/AsyncAPI/gRPC API, no public SDK, no open-source release, and no public GitHub repositories under the `apptronik` org.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apptronik.png
jsonld:
- class_count: 10
  name: Apptronik Context
  property_count: 5
  slug: apptronik-context
layout: provider
modified: '2026-05-24'
name: Apptronik
nav: Providers
network: true
overview: 'Apptronik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Humanoid Robots, General-Purpose Robots, Embodied AI, and Vision Language Action.


  The Apptronik catalog on APIs.io includes 1 JSON-LD context.


  Apptronik''s developer surface includes YouTube channel and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 17.9
      score: 15.4
      weight: 0.15
    base: 15.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apptronik/apptronik-2026-06-20T172336.png
security:
- kind: domain-security
  name: Apptronik Domain Security
  slug: apptronik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apptronik
tags:
- Robotics
- Humanoid Robots
- General-Purpose Robots
- Embodied AI
- Vision Language Action
- Foundation Models
- Apollo
- Manufacturing
- Logistics
- Warehouse Automation
- Hardware
- Austin
website: https://apptronik.com
---
