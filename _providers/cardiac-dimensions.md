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
  href: https://artifacts.apis.io/cardiac-dimensions/security/cardiac-dimensions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardiac-dimensions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardiacdimensions.com/
coverage:
  checked: '2026-08-09'
  detail: Cardiac Dimensions manufactures the CARILLON Mitral Contour System, an implantable Class III cardiac device, and certificate-transparency enumeration of every certificate ever issued for cardiacdimensions.com returns only mail, autodiscover, sslvpn, staging1/2 and www hosts — no api, developer, docs or portal hostname has ever existed — while the WordPress marketing site itself answers every path, including the homepage, with a SiteGround sgcaptcha interstitial.
  evidence:
  - status: 200
    url: https://crt.sh/json?q=cardiacdimensions.com
  - status: 202
    url: https://cardiacdimensions.com/developers
  - status: 202
    url: https://cardiacdimensions.com/openapi.json
  - status: 202
    url: https://cardiacdimensions.com/.well-known/agent-card.json
  - status: 404
    url: https://github.com/cardiacdimensions
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: Cardiac Dimensions is a privately held structural-heart medical device company headquartered in Kirkland, Washington, developing transcatheter therapies for patients with heart failure and functional mitral regurgitation. Its lead product is the CARILLON Mitral Contour System, a minimally invasive, catheter-delivered implant placed in the coronary sinus to reshape the mitral valve annulus and reduce functional mitral regurgitation without open-heart surgery. CARILLON carries a CE Mark in Europe and remains an investigational device in the United States, where the company is completing the EMPOWER pivotal trial. Cardiac Dimensions closed an oversubscribed $53M Series E in March 2025 led by Ally Bridge Group. The company manufactures an implantable Class III medical device and operates no public developer program, API, or software platform.
layout: provider
modified: '2026-08-09'
name: Cardiac Dimensions
nav: Providers
network: true
overview: Cardiac Dimensions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Cardiology, Heart Failure, and Structural Heart.
random_paper: 37
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardiac-dimensions/cardiac-dimensions-2026-09-02T145017.png
security:
- kind: domain-security
  name: Cardiac Dimensions Domain Security
  slug: cardiac-dimensions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cardiac-dimensions
tags:
- Company
- Medical Devices
- Cardiology
- Heart Failure
- Structural Heart
- Transcatheter
- Healthcare
- Medical Technology
website: https://cardiacdimensions.com/
---
