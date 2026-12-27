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
  href: https://artifacts.apis.io/presidio-medical/security/presidio-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presidio-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/presidio-medical/llms/presidio-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presidio-medical-llms.txt
- group: company
  title: ''
  type: Website
  url: https://presidiomedical.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/presidio-medical-inc
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/presidio-medical_stock/
coverage:
  checked: '2026-08-05'
  detail: Presidio Medical manufactures an implantable ultra-low-frequency spinal cord stimulator and has never run a developer program; on top of that its corporate WordPress site went offline sometime after the Internet Archive's last 200 capture on 2026-06-07 and now returns a WP Engine "Site Not Configured" HTTP 404 on every path including the root and a control path, while no api/developer/docs/portal subdomain resolves at all.
  evidence:
  - status: 404
    url: https://presidiomedical.com/
  - status: 404
    url: https://presidiomedical.com/openapi.json
  - status: 404
    url: https://presidiomedical.com/.well-known/agent-card.json
  - status: 404
    url: https://presidiomedical.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: Presidio Medical is a privately held, clinical-stage medical device company headquartered in South San Francisco, California, founded in 2017 by Kenneth Wu and led by CEO and Chairman Michael Onuscheck. It is developing an implantable Ultra Low Frequency (ULF) neuromodulation platform intended to treat diseases of undesired neural activity, with a first indication in chronic nociceptive low back pain. The therapy delivers ultra low frequency current through an epidural spinal cord stimulation (SCS) lead to reversibly inhibit pain-signaling neurons via sodium channel inactivation, positioned as a non-opioid alternative to conventional SCS. The company raised a $72M Series C in 2023 led by Deerfield Management with Invus Opportunities, Action Potential Venture Capital and ShangBay Capital, and received FDA IDE approval for the global pivotal FULFILL randomized controlled trial in the United States and Australia. Presidio Medical sells an implantable medical device, not software;
  it has never operated a developer program, public API, SDK or machine-readable API contract. As of 2026-08-05 its corporate WordPress site at presidiomedical.com is offline, returning a WP Engine "Site Not Configured" HTTP 404 on every path including the root.
layout: provider
modified: '2026-08-05'
name: Presidio Medical
nav: Providers
network: true
overview: Presidio Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neuromodulation, Neurotechnology, and Spinal Cord Stimulation.
random_paper: 27
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.81
  coverage:
    artifact_dirs: 4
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
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Presidio Medical Domain Security
  slug: presidio-medical-domain-security
  summary_line: DMARC
slug: presidio-medical
tags:
- Company
- Medical Devices
- Neuromodulation
- Neurotechnology
- Spinal Cord Stimulation
- Chronic Pain
- Implantable Devices
- Clinical Stage
- Healthcare
- Life Sciences
website: https://presidiomedical.com/
---
