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
  url: https://www.linkedin.com/company/concho-resources
- group: company
  title: ''
  type: Successor Website
  url: https://www.conocophillips.com
- group: other
  title: ''
  type: Acquisition Announcement
  url: https://www.conocophillips.com/news-media/story/conocophillips-completes-acquisition-of-concho-resources/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Concho_Resources
coverage:
  checked: '2026-09-05'
  detail: Concho Resources was absorbed by ConocoPhillips on 2021-01-15 and the brand retired; conchoresources.com now answers every path — including /openapi.json, /llms.txt and all seven probed /.well-known/ documents — with a blanket HTTP 302 to https://www.conocophillips.com/, and api./developer./docs.conchoresources.com are NXDOMAIN.
  evidence:
  - status: 302
    url: https://conchoresources.com/
  - status: 302
    url: https://conchoresources.com/openapi.json
  - status: 302
    url: https://conchoresources.com/.well-known/api-catalog
  - status: 302
    url: https://conchoresources.com/.well-known/agent-card.json
  - status: 200
    url: https://www.conocophillips.com/news-media/story/conocophillips-completes-acquisition-of-concho-resources/
  reason: defunct
  state: none
created: '2025-03-23'
description: Concho Resources, Inc. was an independent oil and natural gas company focused on the acquisition, development, exploration, and production of oil and natural gas properties primarily in the Permian Basin of West Texas and southeast New Mexico. On January 15, 2021, ConocoPhillips completed an all-stock acquisition of Concho Resources at a total enterprise value of $13.3 billion, retiring the Concho brand. This profile is preserved as a historical record; Concho no longer operates under this name and never published any public developer APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/concho-resources.png
layout: provider
modified: '2026-09-05'
name: Concho Resources
nav: Providers
network: true
overview: Concho Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Defunct, Energy, Exploration, Natural Gas, and Oil and Gas.
press:
- date: ''
  title: Concho Resources Increases Delaware Acreage with ...
  url: https://www.oilandgas360.com/concho-resources-increases-delaware-acreage-430-million-acquisition/
- date: ''
  title: 'ConocoPhillips to Acquire Concho Resources: All-Stock ...'
  url: https://www.instagram.com/p/CGiWusHDzlb/
- date: ''
  title: ConocoPhillips to acquire Concho Resources to create 23 ...
  url: https://www.spglobal.com/energy/en/news-research/latest-news/crude-oil/101920-conocophillips-to-acquire-concho-resources-to-create-23-billion-boe-resource-base
- date: ''
  title: Enverus and Concho Resources Develop Solution to ...
  url: https://www.prnewswire.com/news-releases/enverus-and-concho-resources-develop-solution-to-reduce-erroneous-overbilling-300989861.html
- date: ''
  title: ConocoPhillips to buy Concho Resources for $9.7 bln in ...
  url: https://www.reuters.com/world/asia-pacific/conocophillips-buy-concho-resources-97-bln-2020s-top-shale-deal-2020-10-19/
random_paper: 26
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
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
screenshot: https://apis.io/screenshots/concho-resources/concho-resources-2026-06-20T174845.png
slug: concho-resources
tags:
- Defunct
- Energy
- Exploration
- Natural Gas
- Oil and Gas
- Permian Basin
- Upstream
- Fortune 1000
---
