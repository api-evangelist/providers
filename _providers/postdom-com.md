---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
    idempotency: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Postdom platform, documented at the Postdom documentation site.
  name: Postdom API
  slug: postdom-api
artifact_total: 6
asyncapis:
- description: ''
  name: Postdom Com Webhooks
  slug: postdom-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/postdom-com/plans/postdom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postdom-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postdom-com/asyncapi/postdom-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/postdom-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/postdom-com/changelog/postdom-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postdom-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/postdom-com/conventions/postdom-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/postdom-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/postdom-com/conventions/postdom-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postdom-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postdom-com/authentication/postdom-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postdom-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/postdom-com/llms/postdom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postdom-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/postdom-com/well-known/postdom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postdom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postdom-com/hosts/postdom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postdom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postdom-com/vendors/postdom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postdom-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postdom.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://postdom.com/status
- group: auth
  title: ''
  type: Security
  url: https://postdom.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postdom.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://postdom.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://postdom.com/press
- group: start
  title: ''
  type: Login
  url: https://app.postdom.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://postdom.com/docs
- group: company
  title: ''
  type: Blog
  url: https://postdom.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://postdom.com/docs/reference/errors
- group: start
  title: ''
  type: GettingStarted
  url: https://postdom.com/docs/availability
- group: auth
  href: https://artifacts.apis.io/postdom-com/security/postdom-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postdom-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postdom-com/security/postdom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postdom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postdom.com/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract found despite probing API hosts.
  evidence:
  - status: 404
    url: https://api.postdom.com/openapi.json
  - status: 401
    url: https://api.postdom.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Postdom is an AI-powered social media tool that transforms website content into short videos, slideshows, and posts, automatically generating engaging social media material. It offers a free 7‑day trial, tiered pricing plans, and features like brand reading, batch posting, carousel creation, and human approval workflows, targeting businesses looking to boost their online presence.
image: https://postdom.com/social/postdom.png
layout: provider
modified: '2026-11-21'
name: Postdom
nav: Providers
network: true
overview: 'Postdom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Video Generation, Marketing, and Automation.


  The Postdom catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Postdom''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Postdom Plans Pricing
  plan_count: 5
  slug: postdom-com-plans-pricing
random_paper: 18
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 17.9
      score: 24.5
      weight: 0.15
    base: 42.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Postdom Authentication
  slug: postdom-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Postdom Domain Security
  slug: postdom-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Postdom Vulnerability Disclosure
  slug: postdom-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: postdom-com
tags:
- Artificial Intelligence
- Social Media
- Video Generation
- Marketing
- Automation
website: https://postdom.com/
---
