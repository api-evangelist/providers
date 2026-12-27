---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Scribix provides AI video clipping and transcription services via a REST API documented at https://scribix.io/guides. The API base URL is not publicly disclosed.
  name: Scribix API
  slug: scribix-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/scribix-io/plans/scribix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scribix-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scribix-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/scribix-io/llms/scribix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scribix-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/scribix-io/well-known/scribix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scribix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/scribix-io/hosts/scribix-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scribix-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scribix-io/vendors/scribix-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scribix-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scribix.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scribix.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scribix.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scribix.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://scribix.io/guides
- group: auth
  href: https://artifacts.apis.io/scribix-io/security/scribix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scribix.io/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation pages are rendered via JavaScript, preventing automated extraction of a machine‑readable contract.
  evidence:
  - status: 200
    url: https://scribix.io/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Scribix is an AI-powered video clipping platform that transforms long-form audio and video content into short, publish‑ready clips for social media platforms such as YouTube, TikTok, and LinkedIn. Leveraging advanced transcription and content analysis, Scribix identifies key moments, generates concise captions, and formats videos for vertical viewing. The service also offers audio‑to‑text conversion, AI note‑taking, and various tools for creators and marketers to repurpose content efficiently. Operated by CENDRO LABS PTY LTD, Scribix provides both free and paid plans, with the paid tier unlocking higher processing limits, multi‑platform publishing, and premium AI features.
image: https://scribix.io/brand/social.png
layout: provider
modified: '2026-11-23'
name: Scribix
nav: Providers
network: true
overview: 'Scribix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Clip, Social Media, and Transcription.


  Scribix''s developer surface includes pricing, documentation, and 11 more developer resources.'
plans:
- name: Scribix Plans Pricing
  plan_count: 4
  slug: scribix-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scribix Domain Security
  slug: scribix-io-domain-security
  summary_line: TLSv1.3
slug: scribix-io
tags:
- Artificial Intelligence
- Video
- Clip
- Social Media
- Transcription
website: https://scribix.io/
---
