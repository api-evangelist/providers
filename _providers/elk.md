---
access_model:
  confidence: high
  label: Free / Open Source
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Elk''s own server surface, served by its Nuxt runtime at https://elk.zone/api. Four endpoints: list the Mastodon-compatible instances offered in the sign-in picker, build the instance authorize URL, co'
  name: Elk Client API
  slug: elk-client-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/elk/rate-limits/elk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/elk/finops/elk-finops.yml
  title: ''
  type: FinOps
  url: finops/elk-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://elk.zone/blog/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/elk-zone/elk/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/elk-zone/elk/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/elk-zone/elk/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/elk-zone/elk/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/elk/security/elk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elk.zone
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elk-zone
- group: operate
  title: ''
  type: Support
  url: https://github.com/elk-zone/elk/issues
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elk.zone
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elk.zone/guide
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.elk.zone/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/elk-zone/elk/releases
- group: operate
  href: https://artifacts.apis.io/elk/changelog/elk-changelog.yml
  title: Structured changelog artifact
  type: ChangeLog
  url: changelog/elk-changelog.yml
- group: agent
  href: https://artifacts.apis.io/elk/llms/elk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elk-llms.txt
- group: agent
  href: https://artifacts.apis.io/elk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/elk/packages/elk-packages.yml
  title: ''
  type: Packages
  url: packages/elk-packages.yml
- group: design
  href: https://artifacts.apis.io/elk/lifecycle/elk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elk-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/elk/plans/elk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elk-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/elk/privacy/elk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elk-privacy-policy.yml
created: '2024-01-01'
description: 'Elk is a nimble, MIT-licensed Mastodon web client maintained by Anthony Fu, Daniel Roe, Kevin Deng and Patak. It runs as a Nuxt 4 progressive web app at elk.zone and connects to any Mastodon-compatible instance the user chooses, speaking the Mastodon Client API through Masto.js with WebSocket streaming and Web Push notifications. Elk sells no API product and issues no credential of its own: its small server surface at elk.zone/api exists to list sign-in instances and broker the OAuth 2.0 handshake with the user''s own server, and every timeline, post and notification call goes to that instance directly.'
finops:
- has_sources: false
  method: generated
  name: Elk Finops
  primary_unit: request
  service_category: API
  slug: elk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elk.png
layout: provider
modified: '2026-10-06'
name: Elk
nav: Providers
network: true
overview: 'Elk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fediverse, Mastodon, Open Source, Social Network, and Social Media.


  Elk''s developer surface includes engineering blog, support, documentation, getting-started guide, changelog, and 17 more developer resources.'
plans:
- name: Elk Plans Pricing
  plan_count: 0
  slug: elk-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Elk Rate Limits
  slug: elk-rate-limits
scopes:
- name: Elk Scopes
  scope_count: 0
  slug: elk-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: base
      contribution: 4.28
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 27.7
  provenance:
    conformance: derived
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elk/elk-2026-06-20T180618.png
security:
- kind: authentication
  name: Elk Authentication
  slug: elk-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Elk Domain Security
  slug: elk-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Elk Vulnerability Disclosure
  slug: elk-vulnerability-disclosure
  summary_line: Hackerone
slug: elk
tags:
- Fediverse
- Mastodon
- Open Source
- Social Network
- Social Media
- Web-Client
- Progressive Web App
- OAuth
- Authentication
website: https://elk.zone
---
