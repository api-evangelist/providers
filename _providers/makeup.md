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
api_count: 1
apis:
- description: Makeup Information
  name: Makeup
  slug: makeup
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/makeup/hosts/makeup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makeup-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.herokuapp.com//
- group: auth
  href: https://artifacts.apis.io/makeup/security/makeup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://makeup-api.herokuapp.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: OpenAPI spec endpoints on api.herokuapp.com returned HTTP 502 errors, indicating no machine‑readable contract is available.
  evidence:
  - status: 502
    url: https://api.herokuapp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: The Makeup API provides a simple, public RESTful interface to retrieve information about makeup products, including brand, product type, and pricing. It supports GET requests to search for products by various filters such as brand name, product type, and price range, returning JSON data with details and images. The API is openly accessible without authentication and is intended for developers building beauty‑related applications or data analysis tools.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/makeup.png
layout: provider
modified: '2026-05-28'
name: Makeup API
nav: Providers
network: true
overview: 'Makeup API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Public APIs, Makeup, API, and Cosmetics.


  Makeup API''s developer surface includes documentation and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 8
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makeup/makeup-2026-06-20T184911.png
security:
- kind: domain-security
  name: Makeup API Domain Security
  slug: makeup-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: makeup
tags:
- Health
- Public APIs
- Makeup
- API
- Cosmetics
- Product Search
- REST
- JSON - Health - Public APIs
website: http://makeup-api.herokuapp.com/
---
