---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Core open-source Python library for building agentic AI applications. Provides ConversableAgent, AssistantAgent, UserProxyAgent, GroupChat, GroupChatManager, tool/function registration, code execution
  name: AG2 Python Framework
  slug: python-framework
- description: Visual interface for building, configuring, and running AG2 agents and multi-agent workflows. Distributed as the ag2studio Python package and open source on GitHub.
  name: AG2 Studio
  slug: studio
- description: Official collection of sample applications, notebooks, and reference integrations for AG2, including a packaged AutoGen Studio sample app.
  name: Build with AG2 Samples
  slug: build-with-ag2
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ag2/plans/ag2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ag2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ag2/rate-limits/ag2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ag2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ag2/finops/ag2-finops.yml
  title: ''
  type: FinOps
  url: finops/ag2-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ag2ai/ag2/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ag2ai/ag2/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/ag2ai/ag2/blob/main/.github/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ag2ai/ag2/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/ag2ai/ag2/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/ag2/security/ag2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ag2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ag2.ai
- group: start
  title: ''
  type: Portal
  url: https://docs.ag2.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ag2.ai/latest/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ag2ai
- group: other
  title: ''
  type: Repository
  url: https://github.com/ag2ai/ag2
- group: company
  title: ''
  type: Blog
  url: https://docs.ag2.ai/latest/docs/blog/
- group: build
  title: ''
  type: Examples
  url: https://docs.ag2.ai/latest/docs/use-cases/notebooks/Notebooks/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/sNGSwQME3x
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ag2.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ag2.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/ag2/terms/ag2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ag2-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ag2/data-license/ag2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ag2-data-license.yml
created: '2026-05-23'
description: AG2 (formerly AutoGen) is an open-source multi-agent framework and AgentOS hosted by the AG2AI organization. It provides Python building blocks for ConversableAgent, GroupChat, GroupChatManager, RetrieveUserProxyAgent, function/tool use, code execution, and human-in-the-loop patterns. The ecosystem includes the core ag2 / autogen library, the AG2 Studio visual workflow builder, and the build-with-ag2 samples.
finops:
- has_sources: false
  method: generated
  name: AG2 Finops
  primary_unit: ''
  service_category: API
  slug: ag2-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ag2.png
layout: provider
modified: '2026-05-23'
name: AG2
nav: Providers
network: true
overview: 'AG2 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Multi-Agent, AgentOS, AutoGen, and Python.


  AG2''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, code examples, and 16 more developer resources.'
plans:
- name: AG2 Plans Pricing
  plan_count: 1
  slug: ag2-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: AG2 Rate Limits
  slug: ag2-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: base
      contribution: 2.61
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ag2/ag2-2026-06-20T165746.png
security:
- kind: domain-security
  name: AG2 Domain Security
  slug: ag2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ag2
tags:
- AI Agents
- Multi-Agent
- AgentOS
- AutoGen
- Python
- Open Source
- LLM
- Group Chat
- Tool Use
- Human-in-the-loop
website: https://ag2.ai
---
