---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/qatalog/llms/qatalog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qatalog-llms.txt
- group: design
  title: ''
  type: Webhooks
  url: https://clickup.com/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clickup.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.clickup.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clickup.com/
- group: auth
  title: ''
  type: Security
  url: https://clickup.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clickup.com/terms/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clickup.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.clickup.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://clickup.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://clickup.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.clickup.com/docs/connect-an-ai-assistant-to-clickups-mcp-server-1
- group: docs
  title: ''
  type: Documentation
  url: https://help.clickup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.clickup.com/docs/open-api-spec
- group: other
  href: https://artifacts.apis.io/qatalog/hosts/qatalog-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qatalog-hosts.yml
- group: other
  href: https://artifacts.apis.io/qatalog/vendors/qatalog-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qatalog-vendors.yml
- group: build
  href: https://artifacts.apis.io/qatalog/packages/qatalog-packages.yml
  title: ''
  type: SDKs
  url: packages/qatalog-packages.yml
- group: build
  href: https://artifacts.apis.io/qatalog/packages/qatalog-packages.yml
  title: ''
  type: Packages
  url: packages/qatalog-packages.yml
- group: company
  title: ''
  type: Website
  url: https://qatalog.com/
- group: auth
  href: https://artifacts.apis.io/qatalog/security/qatalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qatalog-domain-security.yml
- group: other
  title: ClickUp
  type: Successor
  url: https://clickup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qatalog
- group: company
  title: ClickUp Acquires Qatalog
  type: Newsroom
  url: https://clickup.com/qatalog-acquisition
coverage:
  checked: '2026-12-23'
  detail: 'Qatalog was absorbed by ClickUp (announced 2025-11-12): qatalog.com and every path under it now redirect to clickup.com/qatalog-acquisition, docs.qatalog.com and api.qatalog.com do not resolve, and the only developer surface on offer is ClickUp''s own API, profiled under the clickup slug.'
  evidence:
  - status: 301
    url: https://qatalog.com/
  - status: 200
    url: https://clickup.com/qatalog-acquisition
  - status: 404
    url: https://qatalog.com/privacy
  - status: 200
    url: https://github.com/qatalog
  reason: defunct
  state: none
created: '2026-12-23'
description: Qatalog was a London-based software company that built an AI-powered work hub with enterprise search and AI agents, including a no-index, permission-aware search engine (ActionQuery) that answered questions across a team's connected work apps. Backed by Atomico among others, it was acquired by ClickUp, announced 12 November 2025; qatalog.com now redirects to ClickUp's acquisition page, and Qatalog's technology continues inside the ClickUp workspace. Qatalog never published a standalone public API; the developer surface that exists today is ClickUp's own, profiled separately under the clickup slug.
image: https://avatars.githubusercontent.com/u/56023495?v=4
layout: provider
modified: '2026-12-23'
name: Qatalog
nav: Providers
network: true
overview: 'Qatalog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Acquired, Artificial Intelligence, Enterprise Search, and Knowledge Management.


  Qatalog''s developer surface includes support, changelog, engineering blog, pricing, getting-started guide, documentation, API reference, and 16 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 50.0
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
  name: Qatalog Domain Security
  slug: qatalog-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qatalog
tags:
- Company
- Acquired
- Artificial Intelligence
- Enterprise Search
- Knowledge Management
- Productivity
- Collaboration
- AI Agents
website: https://qatalog.com/
---
