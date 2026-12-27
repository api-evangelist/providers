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
- description: Programmatic API for cleaning audio and video, offering operations like background noise removal and echo reduction.
  name: TidyVid API
  slug: tidyvid-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tidyvid-com/llms/tidyvid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tidyvid-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tidyvid-com/hosts/tidyvid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tidyvid-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tidyvid.com/
- group: auth
  href: https://artifacts.apis.io/tidyvid-com/security/tidyvid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidyvid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tidyvid.com/
coverage:
  detail: API documentation page is a JavaScript-rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://tidyvid.com/docs/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: TidyVid provides an online service that removes background noise and echo from video and audio files. Users can upload media, have the speech cleaned, and download the processed file. The platform offers a free tier of 5 minutes and paid options for longer processing, storing files for two weeks before deletion. It targets creators, podcasters, and anyone needing clear speech in their recordings.
image: https://tidyvid.com/ts_logo.jpg
layout: provider
modified: '2026-11-26'
name: TidyVid
nav: Providers
network: true
overview: 'TidyVid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Video, Noise Reduction, Software-as-a-Service, and Media Processing.


  TidyVid''s developer surface includes documentation and 4 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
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
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TidyVid Domain Security
  slug: tidyvid-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tidyvid-com
tags:
- Audio
- Video
- Noise Reduction
- Software-as-a-Service
- Media Processing
website: https://tidyvid.com/
---
