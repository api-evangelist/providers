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
- description: API for generating AI podcast episodes from text, managing shows and RSS feeds.
  name: AI Podcast Generator API
  slug: ai-podcast-generator-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aipodcastgenerator-io/plans/aipodcastgenerator-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aipodcastgenerator-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aipodcastgenerator-io/llms/aipodcastgenerator-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aipodcastgenerator-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aipodcastgenerator-io/well-known/aipodcastgenerator-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aipodcastgenerator-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aipodcastgenerator-io/hosts/aipodcastgenerator-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aipodcastgenerator-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aipodcastgenerator-io/vendors/aipodcastgenerator-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aipodcastgenerator-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aipodcastgenerator.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aipodcastgenerator.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aipodcastgenerator.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://aipodcastgenerator.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aipodcastgenerator.io/pricing
- group: auth
  href: https://artifacts.apis.io/aipodcastgenerator-io/security/aipodcastgenerator-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aipodcastgenerator-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aipodcastgenerator.io
- group: docs
  title: ''
  type: Documentation
  url: https://aipodcastgenerator.io/llms.txt
coverage:
  checked: '2026-12-23'
  detail: The provider's site offers documentation via llms.txt but no OpenAPI or other machine‑readable contract is publicly available.
  evidence:
  - status: 404
    url: https://aipodcastgenerator.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AI Podcast Generator provides a platform that transforms a topic, article, or document into a fully edited podcast episode featuring two or three AI hosts. Users can customize the content, add chapters, and publish the final audio to their own RSS feed with transcript support. The service offers free credits upon email verification and supports multiple languages, making podcast creation accessible without any credit card required.
image: https://aipodcastgenerator.io/og.jpg
layout: provider
modified: '2026-12-23'
name: AI Podcast Generator
nav: Providers
network: true
overview: 'AI Podcast Generator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Podcasts, Generation, Audio, and Automation.


  AI Podcast Generator''s developer surface includes support, engineering blog, pricing, documentation, and 9 more developer resources.'
plans:
- name: AI Podcast Generator Plans Pricing
  plan_count: 6
  slug: aipodcastgenerator-io-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AI Podcast Generator Domain Security
  slug: aipodcastgenerator-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aipodcastgenerator-io
tags:
- Artificial Intelligence
- Podcasts
- Generation
- Audio
- Automation
website: https://aipodcastgenerator.io
---
