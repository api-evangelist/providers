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
- group: agent
  href: https://artifacts.apis.io/photoresizeinkb/llms/photoresizeinkb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoresizeinkb-llms.txt
- group: other
  href: https://artifacts.apis.io/photoresizeinkb/hosts/photoresizeinkb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/photoresizeinkb-hosts.yml
- group: other
  href: https://artifacts.apis.io/photoresizeinkb/vendors/photoresizeinkb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/photoresizeinkb-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photoresizeinkb.net/privacy
- group: auth
  href: https://artifacts.apis.io/photoresizeinkb/security/photoresizeinkb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoresizeinkb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoresizeinkb.net/
- group: docs
  title: ''
  type: Documentation
  url: https://photoresizeinkb.net/about
coverage:
  checked: '2026-12-03'
  detail: photoresizeinkb.net is a client-side Astro site whose llms.txt states images are never uploaded to a server; /openapi.json, /api, /docs and every agent well-known path return 404, and the submitter confirmed it is not an API.
  evidence:
  - status: 200
    url: https://photoresizeinkb.net/
  - status: 200
    url: https://photoresizeinkb.net/llms.txt
  - status: 404
    url: https://photoresizeinkb.net/openapi.json
  - status: 404
    url: https://photoresizeinkb.net/api
  - status: 404
    url: https://photoresizeinkb.net/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: PhotoResizeInKB (photoresizeinkb.net, styled Photo Resize in KB) is a free browser tool for Indian application forms that resizes a photo or signature to an exact KB limit, pixel size and DPI so the file passes the upload check on exam, job and government portals such as UPSC, SSC, IBPS, NEET and JEE. Processing runs entirely on-device and images are never uploaded. It publishes an llms.txt brief but no API, OpenAPI, MCP server or agent card; the submitter confirmed it is not an API.
image: https://photoresizeinkb.net/og/home.png
layout: provider
modified: '2026-12-03'
name: PhotoResizeInKB
nav: Providers
network: true
overview: 'PhotoResizeInKB is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photo Resize, Image Processing, Browser-Based, No Upload, and Signature Resize.


  PhotoResizeInKB''s developer surface includes documentation and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PhotoResizeInKB Domain Security
  slug: photoresizeinkb-domain-security
  summary_line: TLSv1.3
slug: photoresizeinkb
tags:
- Photo Resize
- Image Processing
- Browser-Based
- No Upload
- Signature Resize
website: https://photoresizeinkb.net/
---
