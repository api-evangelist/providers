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
  url: https://wayray.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wayray.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wayray.com/policy/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@WayRay
- group: auth
  href: https://artifacts.apis.io/wayray/security/wayray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wayray-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wayray/llms/wayray-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wayray-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wayray/terms/wayray-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wayray-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wayray/privacy/wayray-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wayray-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/wayray/data-license/wayray-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wayray-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: WayRay AG was declared bankrupt by the Zurich probate court effective 2023-08-14 and is in liquidation; the static wayray.com archive is still served, but the True AR SDK download the company's own 2018 press release names at wayray.com/sdk now 404s, and no API, spec, or /.well-known document survives on any WayRay host.
  evidence:
  - status: 404
    url: https://wayray.com/sdk
  - status: 200
    url: https://wayray.com/press-releases/SDKlaunch/
  - status: 404
    url: https://wayray.com/openapi.json
  - status: 404
    url: https://wayray.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/wayray
  reason: defunct
  state: none
created: '2026-09-04'
description: WayRay AG was a Swiss deep-tech company, founded in 2012 by Vitaly Ponomarev and headquartered in Zurich, that developed holographic augmented-reality displays for the automotive industry — the Deep Reality Display, an embedded holographic optical element laminated into a vehicle windshield, paired with an AR rendering engine and the True AR SDK for building in-vehicle AR applications. The company raised roughly $140M from Porsche, Hyundai, Alibaba and others and shipped concept integrations with Pininfarina and Karma Automotive, but the Zurich probate court declared its bankruptcy effective 14 August 2023 and its assets have been in liquidation since. The marketing site at wayray.com remains standing as a static archive; the developer surface it once advertised (the True AR SDK download at wayray.com/sdk, a C++ toolkit with an emulator, simulator, docs and samples) now returns 404, and no public web API, OpenAPI, developer portal or package registry presence survives.
image: https://wayray.com/static/2908924d420a329dc51630aa0f385af1/d344a/meta_hero_d259289d3e.jpg
layout: provider
modified: '2026-09-15'
name: WayRay
nav: Providers
network: true
overview: 'WayRay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Augmented Reality, Holographic Display, and Deep Tech.


  WayRay''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wayray/wayray-2026-10-11T194259.png
security:
- kind: domain-security
  name: WayRay Domain Security
  slug: wayray-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: wayray
tags:
- Company
- Automotive
- Augmented Reality
- Holographic Display
- Deep Tech
- Head-Up Display
- Switzerland
- Defunct
website: https://wayray.com/
---
