---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://datost.com'', ''status'': 307, ''note'': ''declared website redirects to https://e1o.com/ — a different registrable domain (datost.com -> e1o.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/datost/security/datost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datost.com
- group: other
  title: ''
  type: Product
  url: https://ed1th.com
created: '2026-07-17'
description: Datost Inc. is a New York applied research lab building hardware and intelligent systems that operate in your environment without demanding constant attention — "computers that come after the screen." Its first public product is ED1TH, a 25-gram pair of AI augmented-reality smart glasses with a 640x480 green Micro-LED in-lens display readable in direct sunlight, hot-swap battery cells, a companion steel smart ring for gesture control, and a privacy-first design with zero cameras and a single hardware-mutable microphone. ED1TH runs ED1TH-OS and handles email, calendar, turn-by-turn navigation, live translation, and meeting transcription in the wearer's field of view. Datost is backed by Y Combinator (Spring 2026) and OpenAI. As a consumer hardware and applied-research company, Datost does not currently publish a public web API, OpenAPI, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datost.png
layout: provider
modified: '2026-07-18'
name: Datost
nav: Providers
network: true
overview: Datost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Augmented Reality, Wearables, and Artificial Intelligence.
random_paper: 15
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datost/datost-2026-10-11T103604.png
security:
- kind: domain-security
  name: Datost Domain Security
  slug: datost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: datost
tags:
- Company
- Hardware
- Augmented Reality
- Wearables
- Artificial Intelligence
- Smart Glasses
- Consumer Electronics
- Optics
website: https://datost.com
---
