---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: fetchfox-net Agentic Access
  operation_count: 35
  slug: fetchfox-net-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 1
apis:
- description: Public social data API providing YouTube, Instagram, TikTok, and Facebook comment endpoints.
  name: Project API
  slug: project-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: Project account and balance endpoints
  name: fetchfox-net Account API
  slug: fetchfox-net-account-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: Batch endpoints — process up to N URLs in one call
  name: fetchfox-net Bulk API
  slug: fetchfox-net-bulk-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: Facebook post and page endpoints
  name: fetchfox-net Facebook API
  slug: fetchfox-net-facebook-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: Instagram post, reel, profile endpoints
  name: fetchfox-net Instagram API
  slug: fetchfox-net-instagram-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  conformant_ops: 1
  description: Public service health
  name: fetchfox-net Status API
  slug: fetchfox-net-status-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: TikTok video, channel, and search endpoints
  name: fetchfox-net Tiktok API
  slug: fetchfox-net-tiktok-api
- baseURL: https://api.fetchfox.net
  baseurl_source: declared
  description: YouTube video, channel, and search endpoints
  name: fetchfox-net YouTube API
  slug: fetchfox-net-youtube-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/fetchfox-net/capabilities/fetchfox-net-capability-edges.yml
  title: fetchfox-net Business Capability Map
  type: CapabilityMap
  url: capabilities/fetchfox-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fetchfox-net/conventions/fetchfox-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fetchfox-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fetchfox-net/authentication/fetchfox-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetchfox-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/fetchfox-net/conformance/fetchfox-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchfox-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchfox-net/llms/fetchfox-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchfox-net-llms.txt
- group: other
  href: https://artifacts.apis.io/fetchfox-net/hosts/fetchfox-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchfox-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fetchfox.net/terms
- group: operate
  title: ''
  type: Support
  url: https://fetchfox.net/support
- group: operate
  title: ''
  type: StatusPage
  url: https://fetchfox.net/status
- group: start
  title: ''
  type: Sandbox
  url: https://fetchfox.net/dashboard/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fetchfox.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchfox.net/pricing
- group: start
  title: ''
  type: Login
  url: https://fetchfox.net/login
- group: docs
  title: ''
  type: Documentation
  url: https://fetchfox.net/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://fetchfox.net/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchfox.net/markdown/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apify.com/api/v2
- group: auth
  href: https://artifacts.apis.io/fetchfox-net/security/fetchfox-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchfox-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchfox.net/
- group: commercial
  href: https://artifacts.apis.io/fetchfox-net/terms/fetchfox-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fetchfox-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fetchfox-net/privacy/fetchfox-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fetchfox-net-privacy-policy.yml
created: '2026-10-30'
description: FetchFox provides structured public social media data via REST and MCP APIs, offering YouTube transcripts, Instagram profiles, TikTok posts, and Facebook comments. Developers can integrate these data streams into agents and applications, with 20 free credits per month and no credit card required. The service emphasizes easy JSON responses, comprehensive documentation, and tools for building social data-driven experiences.
image: https://fetchfox.net/social-preview
layout: provider
modified: '2026-10-30'
name: fetchfox-net
nav: Providers
network: true
overview: 'fetchfox-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Bulk API, Facebook API, and 5 more. Tagged areas include Social Data, Media, YouTube, Instagram, and TikTok.


  The fetchfox-net catalog on APIs.io includes 1 Spectral governance ruleset.


  fetchfox-net''s developer surface includes authentication, support, sandbox, pricing, documentation, changelog, getting-started guide, and 14 more developer resources.'
plans:
- name: fetchfox-net Plans Pricing
  plan_count: 4
  slug: fetchfox-net-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: fetchfox-net Rate Limits
  slug: fetchfox-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: fetchfox-net API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: fetchfox-net-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.11
  coverage:
    artifact_dirs: 31
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fetchfox-net/fetchfox-net-2026-11-03T131937.png
security:
- kind: authentication
  name: fetchfox-net Authentication
  slug: fetchfox-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: fetchfox-net Domain Security
  slug: fetchfox-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: fetchfox-net-credits-skill
  slug: fetchfox-net-credits-skill
- name: fetchfox-net-facebook-skill
  slug: fetchfox-net-facebook-skill
- name: fetchfox-net-instagram-skill
  slug: fetchfox-net-instagram-skill
- name: fetchfox-net-status-skill
  slug: fetchfox-net-status-skill
- name: fetchfox-net-tiktok-skill
  slug: fetchfox-net-tiktok-skill
- name: fetchfox-net-youtube-skill
  slug: fetchfox-net-youtube-skill
slug: fetchfox-net
tags:
- Social Data
- Media
- YouTube
- Instagram
- TikTok
website: https://fetchfox.net/
---
