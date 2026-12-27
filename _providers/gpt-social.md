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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SocialGPT video editing platform, documented at the guides.
  name: SocialGPT API
  slug: socialgpt-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gpt-social/plans/gpt-social-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gpt-social-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gpt-social/llms/gpt-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpt-social-llms.txt
- group: agent
  href: https://artifacts.apis.io/gpt-social/well-known/gpt-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpt-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpt-social/hosts/gpt-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpt-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpt-social/vendors/gpt-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpt-social-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.gpt.social/login
- group: auth
  href: https://artifacts.apis.io/gpt-social/security/gpt-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpt-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpt.social/
- group: docs
  title: ''
  type: Documentation
  url: https://gpt.social/guides/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://gpt.social/pricing
- group: company
  title: ''
  type: Blog
  url: https://gpt.social/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpt.social/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpt.social/privacy-policy
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://gpt.social/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: SocialGPT is an AI-powered video editing platform that lets users edit footage by simply describing desired cuts, captions, music, and camera moves. The service automates the editing workflow, generating polished videos with AI-driven precision and creative control, aimed at creators seeking fast, intuitive video production.
image: https://gpt.social/opengraph-image?83a744c0948657e2
layout: provider
modified: '2026-11-10'
name: SocialGPT
nav: Providers
network: true
overview: 'SocialGPT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Editing, Software-as-a-Service, and Media.


  SocialGPT''s developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: SocialGPT Plans Pricing
  plan_count: 2
  slug: gpt-social-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpt-social/gpt-social-2026-12-08T213027.png
security:
- kind: domain-security
  name: SocialGPT Domain Security
  slug: gpt-social-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gpt-social
tags:
- Company
- Artificial Intelligence
- Video Editing
- Software-as-a-Service
- Media
- Creator Tools
website: https://gpt.social/
---
