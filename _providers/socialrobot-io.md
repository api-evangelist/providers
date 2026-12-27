---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: SocialRobot Agentic Access
  operation_count: 24
  slug: socialrobot-io-agentic-access
  summary_line: 24 operations · 17 acting
api_count: 1
apis:
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Accounts API from SocialRobot — 1 operation(s) for accounts.
  name: SocialRobot Accounts API
  slug: socialrobot-io-accounts-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Analytics API from SocialRobot — 1 operation(s) for analytics.
  name: SocialRobot Analytics API
  slug: socialrobot-io-analytics-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Media API from SocialRobot — 2 operation(s) for media.
  name: SocialRobot Media API
  slug: socialrobot-io-media-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Pinterest API from SocialRobot — 2 operation(s) for pinterest.
  name: SocialRobot Pinterest API
  slug: socialrobot-io-pinterest-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Posts API from SocialRobot — 3 operation(s) for posts.
  name: SocialRobot Posts API
  slug: socialrobot-io-posts-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The Schedulers API from SocialRobot — 10 operation(s) for schedulers.
  name: SocialRobot Schedulers API
  slug: socialrobot-io-schedulers-api
- baseURL: https://socialrobot.io/api/v1
  baseurl_source: declared
  description: The TikTok API from SocialRobot — 2 operation(s) for tiktok.
  name: SocialRobot Tik Tok API
  slug: socialrobot-io-tiktok-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/socialrobot-io/capabilities/socialrobot-io-capability-edges.yml
  title: SocialRobot Business Capability Map
  type: CapabilityMap
  url: capabilities/socialrobot-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialrobot.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialrobot.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/socialrobot-io/agentic-access/socialrobot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socialrobot-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/socialrobot-io/plans/socialrobot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialrobot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialrobot-io/rules/socialrobot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/socialrobot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/socialrobot-io/json-ld/socialrobot-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialrobot-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialrobot-io/vocabulary/socialrobot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialrobot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/socialrobot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socialrobot-io/data-model/socialrobot-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialrobot-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/socialrobot-io/errors/socialrobot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialrobot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialrobot-io/conformance/socialrobot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialrobot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialrobot-io/llms/socialrobot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialrobot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialrobot-io/well-known/socialrobot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialrobot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialrobot-io/hosts/socialrobot-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialrobot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialrobot-io/vendors/socialrobot-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialrobot-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://socialrobot.io/login
- group: auth
  href: https://artifacts.apis.io/socialrobot-io/authentication/socialrobot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialrobot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/socialrobot-io/security/socialrobot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialrobot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialrobot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://socialrobot.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://socialrobot.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://socialrobot.io/blog
created: '2026-11-24'
description: SocialRobot provides a social media scheduling platform for small businesses, offering AI‑assisted content creation, multi‑channel publishing, and analytics. The service includes a REST API for developers, integrations with popular AI agents, and a no‑code n8n node. It supports platforms such as X, Instagram, LinkedIn, TikTok, and more, with free and paid plans.
image: https://socialrobot.io/api/og?title=Social+media+for+small+businesses.+Made+simple.&description=Plan+a+week+of+posts+in+one+sitting.+Write+once%2C+see+each+network%2C+they+go+out+on+time.+For+small+businesses.+Free+plan%2C+no+card.
jsonld:
- class_count: 6
  name: Socialrobot Io Context
  property_count: 3
  slug: socialrobot-io-context
layout: provider
modified: '2026-11-24'
name: SocialRobot
nav: Providers
network: true
overview: 'SocialRobot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Analytics API, Media API, and 4 more. Tagged areas include Social Media, Scheduling, Artificial Intelligence, Small Business, and Automation.


  The SocialRobot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialRobot''s developer surface includes authentication, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: SocialRobot Plans Pricing
  plan_count: 6
  slug: socialrobot-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SocialRobot API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: socialrobot-io-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SocialRobot Authentication
  slug: socialrobot-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SocialRobot Domain Security
  slug: socialrobot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: socialrobot-io-create-and-list-posts
  slug: socialrobot-io-create-and-list-posts
  url: https://artifacts.apis.io/socialrobot-io/skills/socialrobot-io-create-and-list-posts.md
- name: socialrobot-io-pinterest-create-and-get-board
  slug: socialrobot-io-pinterest-create-and-get-board
  url: https://artifacts.apis.io/socialrobot-io/skills/socialrobot-io-pinterest-create-and-get-board.md
slug: socialrobot-io
tags:
- Social Media
- Scheduling
- Artificial Intelligence
- Small Business
- Automation
website: https://socialrobot.io/
---
