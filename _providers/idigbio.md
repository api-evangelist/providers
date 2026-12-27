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
api_count: 1
apis:
- description: Access millions of museum specimens from organizations around the world
  name: iDigBio
  slug: idigbio
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/idigbio/hosts/idigbio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/idigbio-hosts.yml
- group: other
  href: https://artifacts.apis.io/idigbio/vendors/idigbio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/idigbio-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/idigbio/idigbio-search-api/wiki
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: The provider's documentation is publicly accessible at https://idigbio.gbif.us but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://idigbio.gbif.us
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Integrated Digitized Biocollections (iDigBio) provides open access to millions of biodiversity specimen records from museums and research institutions worldwide, enabling researchers, educators, and the public to discover, explore, and analyze digitized natural history data through a searchable web portal and API. The platform aggregates data via the GBIF network, offering rich metadata, images, and occurrence information to support scientific discovery and biodiversity monitoring.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idigbio.png
layout: provider
modified: '2026-05-28'
name: iDigBio
nav: Providers
network: true
overview: iDigBio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Science, Biodiversity, Museums, and API.
random_paper: 7
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idigbio/idigbio-2026-06-20T183209.png
slug: idigbio
tags:
- Public APIs
- Science
- Biodiversity
- Museums
- API
- Search
- Data Access
- REST
- JSON
- Elasticsearch
- Mapping - Public APIs - Science - Biodiversity - Museums
---
