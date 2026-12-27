---
access_model:
  confidence: low
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/audiotomidi-dev/plans/audiotomidi-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audiotomidi-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/audiotomidi-dev/llms/audiotomidi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audiotomidi-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/audiotomidi-dev/well-known/audiotomidi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audiotomidi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/audiotomidi-dev/hosts/audiotomidi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audiotomidi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/audiotomidi-dev/vendors/audiotomidi-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audiotomidi-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audiotomidi.dev/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://audiotomidi.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audiotomidi.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://audiotomidi.dev/pricing
- group: auth
  href: https://artifacts.apis.io/audiotomidi-dev/security/audiotomidi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiotomidi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audiotomidi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://audiotomidi.dev/api-docs
coverage:
  checked: '2026-12-05'
  detail: API documentation is served as markdown but the spec is not machine‑readable.
  evidence:
  - status: 200
    url: https://audiotomidi.dev/api-docs.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: AudioToMIDI.dev provides a free, in‑browser audio‑to‑MIDI conversion service. Users can upload MP3, WAV, FLAC, OGG or M4A files up to 15 minutes long, or hum a melody, and receive a downloadable .mid file with piano‑roll visualization, quantization and BPM control. No account or upload to a server is required; processing happens locally in the browser.
image: https://audiotomidi.dev/og.jpg
layout: provider
modified: '2026-12-05'
name: AudioToMIDI.dev
nav: Providers
network: true
overview: 'AudioToMIDI.dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, MIDI, Conversion, and Free.


  AudioToMIDI.dev''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: AudioToMIDI.dev Plans Pricing
  plan_count: 4
  slug: audiotomidi-dev-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audiotomidi-dev/audiotomidi-dev-2026-12-08T193245.png
security:
- kind: domain-security
  name: AudioToMIDI.dev Domain Security
  slug: audiotomidi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: audiotomidi-dev
tags:
- Company
- Audio
- MIDI
- Conversion
- Free
- Browser
website: https://audiotomidi.dev/
---
