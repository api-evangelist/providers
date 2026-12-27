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
- group: company
  title: ''
  type: Website
  url: https://shoulderinnovations.com/
- group: company
  title: ''
  type: Blog
  url: https://shoulderinnovations.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shoulderinnovations.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://shoulderinnovations.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://shoulderinnovations.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.shoulderinnovations.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shoulder-innovations/
- group: auth
  href: https://artifacts.apis.io/shoulder-innovations/security/shoulder-innovations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoulder-innovations-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shoulder-innovations/llms/shoulder-innovations-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoulder-innovations-llms.txt
coverage:
  checked: '2026-08-27'
  detail: Shoulder Innovations sells shoulder implants and one first-party clinical application, ProVoyance, which is delivered to surgeons through a login portal at portal.si.genesisplanningsoftware.com that answers HTTP 200 with the same 1463-byte React shell for every path including /openapi.json and every /.well-known/ path - there is no developer site, no API reference and no machine-readable contract on any host it serves.
  evidence:
  - status: 404
    url: https://shoulderinnovations.com/openapi.json
  - status: 404
    url: https://shoulderinnovations.com/developers
  - status: 404
    url: https://shoulderinnovations.com/.well-known/agent-card.json
  - status: 200
    url: https://portal.si.genesisplanningsoftware.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/shoulder-innovations
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: Shoulder Innovations is a commercial-stage medical technology company headquartered in Grand Rapids, Michigan, focused exclusively on the shoulder surgical care market. Founded in 2009 by Dr. Steve Gunther, it develops the InSet(R) shoulder arthroplasty portfolio - the InSet Glenoid, InSet Total Shoulder and InSet Reverse Shoulder systems, the I-Series humeral stems and a streamlined one- and two-tray instrument system - built around inset glenoid fixation designed to reduce the "rocking horse" forces implicated in glenoid implant failure. It also publishes ProVoyance(R) Shoulder, a first-party AI/ML pre-operative planning application that turns CT imaging into 3D bone reconstructions and is delivered to surgeons through a customer login portal. The company listed publicly in July 2025 under the ticker SI. It ships no public API, SDK, webhook surface or developer program; ProVoyance is an end-user clinical application, not a platform.
image: https://shoulderinnovations.com/wp-content/uploads/2025/01/shoulder_innovations_white_logo-1-1-1024x258.png
layout: provider
modified: '2026-08-27'
name: Shoulder Innovations
nav: Providers
network: true
overview: 'Shoulder Innovations is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Technology, Health, and Orthopedics.


  Shoulder Innovations'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shoulder-innovations/shoulder-innovations-2026-09-02T155318.png
security:
- kind: domain-security
  name: Shoulder Innovations Domain Security
  slug: shoulder-innovations-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shoulder-innovations
tags:
- Company
- Medical Devices
- Medical Technology
- Health
- Orthopedics
- Surgery
- Shoulder Arthroplasty
- Implants
- Surgical Planning Software
- Healthcare
website: https://shoulderinnovations.com/
---
