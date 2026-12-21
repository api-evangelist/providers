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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/transcribevideo-net/plans/transcribevideo-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcribevideo-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/transcribevideo-net/llms/transcribevideo-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcribevideo-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/transcribevideo-net/well-known/transcribevideo-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcribevideo-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcribevideo-net/hosts/transcribevideo-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcribevideo-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcribevideo-net/vendors/transcribevideo-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcribevideo-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transcribevideo-net/security/transcribevideo-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcribevideo-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcribevideo.net
- group: docs
  title: ''
  type: Documentation
  url: https://transcribevideo.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://transcribevideo.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcribevideo.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcribevideo.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://transcribevideo.net/support
- group: company
  title: ''
  type: Blog
  url: https://transcribevideo.net/blog
coverage:
  checked: '2026-12-13'
  detail: Documentation is present but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://transcribevideo.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: TranscribeVideo.net offers an online video and audio transcription service that runs in the browser. Users can upload audio up to 60 minutes or video up to 10 minutes, receive timed transcripts with speaker labels, and export to TXT, DOCX, SRT, VTT or Markdown. Optional translation into 31 languages and AI‑generated summaries are available. The platform provides free credits for a trial and paid plans based on minutes transcribed, with private storage and automatic refunds for failed jobs.
image: https://transcribevideo.net/og.jpg
layout: provider
modified: '2026-12-13'
name: transcribevideo.net
nav: Providers
network: true
overview: 'transcribevideo.net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcription, Video, Audio, and Speech-to-Text.


  transcribevideo.net''s developer surface includes documentation, pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: transcribevideo.net Plans Pricing
  plan_count: 2
  slug: transcribevideo-net-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: transcribevideo.net Domain Security
  slug: transcribevideo-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcribevideo-net
tags:
- Company
- Transcription
- Video
- Audio
- Speech-to-Text
- Software-as-a-Service
website: https://transcribevideo.net
---
