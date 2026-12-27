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
- description: API documented at GoMarble's developer portal providing paid‑media automation features.
  name: GoMarble API
  slug: gomarble-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gomarble-ai/plans/gomarble-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gomarble-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gomarble-ai/changelog/gomarble-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gomarble-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gomarble-ai/conformance/gomarble-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gomarble-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gomarble-ai/llms/gomarble-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gomarble-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gomarble-ai/well-known/gomarble-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gomarble-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gomarble-ai/hosts/gomarble-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gomarble-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gomarble-ai/vendors/gomarble-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gomarble-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gomarble.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://apps.gomarble.ai/users/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.gomarble.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gomarble.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gomarble.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.gomarble.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://portal.gomarble.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.gomarble.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.gomarble.ai/collections/6233264-getting-started-with-gomarble-ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.gomarble.ai/
- group: auth
  href: https://artifacts.apis.io/gomarble-ai/security/gomarble-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gomarble-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gomarble.ai/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.gomarble.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GoMarble is an AI‑powered paid‑media platform that automates campaign creation, optimization and reporting. The service lets marketers define goals, and autonomous agents generate ad copy, select audiences, bid in real time, and provide transparent performance dashboards. By combining large language models with media buying APIs, GoMarble aims to reduce manual workload while keeping human oversight over spend and creative decisions. The company emphasizes agent‑human collaboration, data‑driven insights, and compliance with advertising standards.
image: https://framerusercontent.com/assets/Xcu5CLEXBKIHwMY8AUKTScE48.png
layout: provider
modified: '2026-11-10'
name: GoMarble
nav: Providers
network: true
overview: 'GoMarble is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Paid Media, Automation, and Advertising.


  GoMarble''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: GoMarble Plans Pricing
  plan_count: 4
  slug: gomarble-ai-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 30.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.01
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gomarble-ai/gomarble-ai-2026-12-08T212827.png
security:
- kind: domain-security
  name: GoMarble Domain Security
  slug: gomarble-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gomarble-ai
tags:
- Artificial Intelligence
- Marketing
- Paid Media
- Automation
- Advertising
website: https://www.gomarble.ai/
---
