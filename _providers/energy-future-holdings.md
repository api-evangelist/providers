---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/energy-future-holdings
- group: other
  title: ''
  type: SuccessorProfile
  url: https://www.vistracorp.com
- group: other
  title: ''
  type: SuccessorProfile
  url: https://www.sempra.com
- group: other
  title: ''
  type: SuccessorProfile
  url: https://www.oncor.com
coverage:
  checked: '2026-09-06'
  detail: Energy Future Holdings Corp. was dissolved by its 2014-2018 Chapter 11 restructuring into Vistra Energy and Sempra/Oncor, and its own domain energyfutureholdings.com now terminates TLS on a WP Engine wildcard certificate and returns the "Site Not Configured" 404 shell on every path including the root, while efhcorp.com serves only a searchvity.com domain-parking frameset — there is no company site left to carry a developer program.
  evidence:
  - status: 404
    url: https://energyfutureholdings.com/
  - status: 404
    url: https://energyfutureholdings.com/.well-known/api-catalog
  - status: 404
    url: https://energyfutureholdings.com/openapi.json
  - status: 404
    url: https://energyfutureholdings.com/.well-known/agent-card.json
  - status: 200
    url: https://efhcorp.com/
  - status: 404
    url: https://efhcorp.com/llms.txt
  reason: defunct
  state: none
created: '2026-03-24'
description: Energy Future Holdings was a Dallas-based privately held energy company involved in electricity generation, mining, wholesale energy trading, transmission and distribution, and retail electricity through subsidiaries Luminant, Oncor, and TXU Energy. The company filed for Chapter 11 bankruptcy in 2014 and was succeeded by Vistra Corp (which absorbed Luminant and TXU Energy generation/retail operations) and Sempra Texas Utilities (which acquired Oncor). No active developer APIs are offered under the Energy Future Holdings name.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/energy-future-holdings.png
layout: provider
modified: '2026-09-06'
name: Energy Future Holdings
nav: Providers
network: true
overview: Energy Future Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electricity, Utilities, Power Generation, and Electricity Transmission.
press:
- date: ''
  title: 'Utility 2.0: The Deep-Dive on Vistra Corp''s (VST) AI- ...'
  url: https://markets.financialcontent.com/stocks/article/finterra-2026-1-22-utility-20-the-deep-dive-on-vistra-corps-vst-ai-powered-transformation
- date: ''
  title: 'Factbox: Energy Future Holdings'' road to bankruptcy'
  url: https://www.reuters.com/article/world/americas/factbox-energy-future-holdings-road-to-bankruptcy-idUSBREA3S0K5/
- date: ''
  title: Energy Future Holdings Corp., the Second-Largest Public ...
  url: https://lawreview.law.lsu.edu/archives/2310
- date: ''
  title: Ace Welch - Energy Future Holdings
  url: https://www.linkedin.com/in/ace-welch-455b4526
- date: ''
  title: AI + EV = Can Utilities Generate Enough Power?
  url: https://gabelli.com/research/ai-ev-can-utilities-generate-enough-power/
random_paper: 23
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/energy-future-holdings/energy-future-holdings-2026-06-20T180703.png
slug: energy-future-holdings
tags:
- Energy
- Electricity
- Utilities
- Power Generation
- Electricity Transmission
- Retail Energy
- Holding Company
- Defunct Company
---
