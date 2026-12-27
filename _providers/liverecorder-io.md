---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
api_count: 1
apis:
- description: Remote MCP server allowing developers to integrate recording capabilities via OAuth 2.1 and API keys. Documentation at /mcp-server.
  name: Live Recorder MCP API
  slug: live-recorder-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liverecorder-io/plans/liverecorder-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liverecorder-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/liverecorder-io/llms/liverecorder-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liverecorder-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/liverecorder-io/well-known/liverecorder-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liverecorder-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/liverecorder-io/hosts/liverecorder-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liverecorder-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/liverecorder-io/vendors/liverecorder-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liverecorder-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liverecorder.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://liverecorder.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liverecorder.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://liverecorder.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://liverecorder.io/pricing
- group: auth
  href: https://artifacts.apis.io/liverecorder-io/security/liverecorder-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liverecorder-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liverecorder.io
- group: docs
  title: ''
  type: Documentation
  url: https://liverecorder.io/mcp-server
coverage:
  checked: '2026-12-13'
  detail: Documentation page /mcp-server returns HTML with JavaScript and no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://liverecorder.io/mcp-server
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Live Recorder offers a free online screen recorder with webcam and audio support, running entirely in the browser without installation. Users can capture video, add AI‑generated transcripts, trim intelligently, and download MP4 files without watermarks. The service also provides a remote MCP server for developers to integrate recording capabilities via OAuth 2.1 and API keys, with documentation at /mcp‑server.
image: https://liverecorder.io/og.jpg
layout: provider
modified: '2026-12-13'
name: liverecorder.io
nav: Providers
network: true
overview: 'liverecorder.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screen Recorder, Video Capture, Webcam, and AITranscripts.


  liverecorder.io''s developer surface includes support, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: liverecorder.io Plans Pricing
  plan_count: 9
  slug: liverecorder-io-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: liverecorder.io Domain Security
  slug: liverecorder-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liverecorder-io
tags:
- Company
- Screen Recorder
- Video Capture
- Webcam
- AITranscripts
website: https://liverecorder.io
---
