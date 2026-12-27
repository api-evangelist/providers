---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/swerve/hosts/swerve-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swerve-hosts.yml
- group: other
  href: https://artifacts.apis.io/swerve/vendors/swerve-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swerve-vendors.yml
- group: auth
  href: https://artifacts.apis.io/swerve/security/swerve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swerve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getswerve.com/
- group: operate
  title: ''
  type: Support
  url: https://www.getswerve.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getswerve.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getswerve.com/privacy
- group: other
  title: ''
  type: AgeAssurance
  url: https://www.getswerve.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://www.getswerve.com/safety
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.getswerve.com/content-guidelines
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getswerve.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Swerve is a consumer AI interactive-fiction app on iOS and Android; getswerve.com links no docs or developer pages, /docs, /api, /developers and /openapi.json all 404, and robots.txt disallows the app's private /api/ backend, which was not called.
  evidence:
  - status: 200
    url: https://www.getswerve.com/
  - status: 404
    url: https://www.getswerve.com/docs
  - status: 404
    url: https://www.getswerve.com/developers
  - status: 404
    url: https://www.getswerve.com/llms.txt
  - status: 200
    url: https://www.getswerve.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Swerve (Swerve: AI Chat & Stories) is an interactive fiction app for adults, published by MSPW Labs, Inc. and backed by Y Combinator, where users play romance, fantasy and drama stories in their own words with AI characters, one-on-one or in groups, create and share their own characters, and branch or rewrite story paths. It ships on iPhone and Android with a web version on a waitlist; it is free to play with optional gem packs and subscriptions. Swerve publishes no public developer API, SDK or MCP server.'
image: https://getswerve.com/opengraph-image?0a7dcbaec2d9281d
layout: provider
modified: '2026-12-24'
name: Swerve
nav: Providers
network: true
overview: 'Swerve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consumer, Interactive Fiction, and Chatbots.


  Swerve''s developer surface includes support and 10 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swerve Domain Security
  slug: swerve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swerve
tags:
- Company
- Artificial Intelligence
- Consumer
- Interactive Fiction
- Chatbots
- Mobile App
- Entertainment
website: https://www.getswerve.com/
---
