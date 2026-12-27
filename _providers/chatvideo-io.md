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
- description: API for ChatVideo.io platform
  name: ChatVideo API
  slug: chatvideo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/chatvideo-io/plans/chatvideo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatvideo-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chatvideo-io/llms/chatvideo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatvideo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/chatvideo-io/well-known/chatvideo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatvideo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatvideo-io/hosts/chatvideo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatvideo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chatvideo-io/vendors/chatvideo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatvideo-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatvideo.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://chatvideo.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatvideo.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://chatvideo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://chatvideo.io/pricing
- group: auth
  href: https://artifacts.apis.io/chatvideo-io/security/chatvideo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatvideo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatvideo.io
- group: docs
  title: ''
  type: Documentation
  url: https://chatvideo.io/llms.txt
coverage:
  checked: '2026-12-13'
  detail: Provider documentation is markdown and llms.txt but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 404
    url: https://chatvideo.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: ChatVideo.io offers an AI-powered avatar video creation platform that lets users select a presenter, type a script, choose a voice, and generate labelled presenter videos directly in the browser. The service operates on a pay‑per‑second model, providing a quick way to produce personalized video content for marketing, education, or entertainment without needing filming equipment or editing skills. It targets creators and businesses seeking scalable video production with AI avatars.
image: https://chatvideo.io/og.jpg
layout: provider
modified: '2026-12-13'
name: ChatVideo.io
nav: Providers
network: true
overview: 'ChatVideo.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Avatars, Platform, and Software-as-a-Service.


  ChatVideo.io''s developer surface includes support, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: ChatVideo.io Plans Pricing
  plan_count: 7
  slug: chatvideo-io-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 9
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
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ChatVideo.io Domain Security
  slug: chatvideo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chatvideo-io
tags:
- Artificial Intelligence
- Video
- Avatars
- Platform
- Software-as-a-Service
- Company
website: https://chatvideo.io
---
