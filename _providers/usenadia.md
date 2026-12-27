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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: UseNadia Agentic Access
  operation_count: 1
  slug: usenadia-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Public API for scheduling posts and media uploads.
  name: UseNadia Public API
  slug: usenadia-public-api
artifact_total: 9
asyncapis:
- description: ''
  name: Usenadia Webhooks
  slug: usenadia-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/usenadia/agentic-access/usenadia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usenadia-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usenadia/plans/usenadia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usenadia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usenadia/rules/usenadia-rules.yml
  title: ''
  type: Spectral
  url: rules/usenadia-rules.yml
- group: agent
  href: https://artifacts.apis.io/usenadia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usenadia/asyncapi/usenadia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usenadia-webhooks.yml
- group: build
  href: https://artifacts.apis.io/usenadia/cli/usenadia-cli.yml
  title: ''
  type: CLI
  url: cli/usenadia-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://usenadia.com/contact
- group: auth
  href: https://artifacts.apis.io/usenadia/authentication/usenadia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usenadia-authentication.yml
- group: design
  href: https://artifacts.apis.io/usenadia/conformance/usenadia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usenadia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/usenadia/well-known/usenadia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usenadia-security.txt
- group: agent
  href: https://artifacts.apis.io/usenadia/well-known/usenadia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usenadia-well-known.yml
- group: other
  href: https://artifacts.apis.io/usenadia/hosts/usenadia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usenadia-hosts.yml
- group: other
  href: https://artifacts.apis.io/usenadia/vendors/usenadia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usenadia-vendors.yml
- group: build
  href: https://artifacts.apis.io/usenadia/packages/usenadia-packages.yml
  title: ''
  type: SDKs
  url: packages/usenadia-packages.yml
- group: build
  href: https://artifacts.apis.io/usenadia/packages/usenadia-packages.yml
  title: ''
  type: Packages
  url: packages/usenadia-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usenadia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usenadia.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://usenadia.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://usenadia.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://usenadia.com/docs/general/quickstart.html
- group: docs
  title: ''
  type: APIReference
  url: https://usenadia.com/docs
- group: auth
  href: https://artifacts.apis.io/usenadia/security/usenadia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usenadia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usenadia/security/usenadia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usenadia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usenadia.com
- group: docs
  title: ''
  type: Documentation
  url: https://usenadia.com/openapi.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://usenadia.com/openapi.json
  - status: 401
    url: https://app.usenadia.com/api/mcp
  - status: 200
    url: https://usenadia.com
  reason: partner-login
  state: gated
created: '2026-12-14'
description: UseNadia is a social media scheduling platform that lets creators publish video content across Instagram, TikTok, YouTube, X, LinkedIn, Threads, Bluesky, Discord and Telegram. It offers automatic direct messages, analytics, and supports AI assistance via Claude and ChatGPT. The service is free for up to two accounts, with paid plans for additional features.
image: https://usenadia.com/og-en.png
layout: provider
modified: '2026-12-14'
name: UseNadia
nav: Providers
network: true
overview: 'UseNadia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Video, Marketing, and Automation.


  The UseNadia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  UseNadia''s developer surface includes CLI, authentication, pricing, changelog, getting-started guide, API reference, documentation, and 18 more developer resources.'
plans:
- name: UseNadia Plans Pricing
  plan_count: 4
  slug: usenadia-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: UseNadia API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: usenadia-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    base: 45.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UseNadia Authentication
  slug: usenadia-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UseNadia Domain Security
  slug: usenadia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: UseNadia Vulnerability Disclosure
  slug: usenadia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: upload-file
  slug: usenadia-upload
  url: https://artifacts.apis.io/usenadia/skills/usenadia-upload.md
slug: usenadia
tags:
- Social Media
- Scheduling
- Video
- Marketing
- Automation
website: https://usenadia.com
---
