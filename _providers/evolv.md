---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://participants.evolv.ai
  baseurl_source: declared
  description: The Evolv Participant API is the runtime edge API the client SDKs call to fetch a participant's experiment configuration and allocations for an environment, and to ingest context and behavioral events
  name: Evolv Participant API
  slug: evolv-participant-api
artifact_total: 10
collections:
- collection_type: postman
  name: Evolv
  slug: postman-evolv-participant-api
common:
- group: operate
  href: https://artifacts.apis.io/evolv/rate-limits/evolv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evolv-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.evolv.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.evolv.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.evolv.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evolv-ai
- group: build
  href: https://artifacts.apis.io/evolv/packages/evolv-packages.yml
  title: ''
  type: SDKs
  url: packages/evolv-packages.yml
- group: build
  href: https://artifacts.apis.io/evolv/packages/evolv-packages.yml
  title: ''
  type: Packages
  url: packages/evolv-packages.yml
- group: build
  href: https://artifacts.apis.io/evolv/cli/evolv-cli.yml
  title: ''
  type: CLI
  url: cli/evolv-cli.yml
- group: auth
  href: https://artifacts.apis.io/evolv/authentication/evolv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evolv-authentication.yml
- group: start
  href: https://artifacts.apis.io/evolv/sandbox/evolv-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/evolv-sandbox.yml
- group: design
  href: https://artifacts.apis.io/evolv/conventions/evolv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evolv-conventions.yml
- group: design
  href: https://artifacts.apis.io/evolv/lifecycle/evolv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evolv-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/evolv/changelog/evolv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evolv-changelog.yml
- group: agent
  href: https://artifacts.apis.io/evolv/mcp/evolv-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/evolv-mcp.yml
- group: design
  href: https://artifacts.apis.io/evolv/conformance/evolv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evolv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evolv/llms/evolv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolv-llms.txt
- group: auth
  href: https://artifacts.apis.io/evolv/security/evolv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolv-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://app.evolv.ai
- group: commercial
  href: https://artifacts.apis.io/evolv/plans/evolv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolv-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evolv/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/evolv/skills/evolv-allocate-participant.md
  title: ''
  type: AgentSkill
  url: skills/evolv-allocate-participant.md
- group: agent
  href: https://artifacts.apis.io/evolv/skills/evolv-record-events.md
  title: ''
  type: AgentSkill
  url: skills/evolv-record-events.md
- group: agent
  href: https://artifacts.apis.io/evolv/skills/evolv-offline-preallocations.md
  title: ''
  type: AgentSkill
  url: skills/evolv-offline-preallocations.md
created: '2026-07-17'
description: Evolv AI (formerly Sentient Ascend) is an experience optimization and autonomous experimentation platform that continuously tests and personalizes digital experiences using machine learning. Its Participant API and official client SDKs for JavaScript, iOS, Android, PHP and React allocate visitors to experiment variants, deliver optimized configurations, and ingest behavioral events so AI-driven optimization can evolve web and app experiences without manual A/B-test management. Enterprises use Evolv AI to automate conversion-rate optimization and personalization across their digital properties.
examples:
- key_count: 1
  name: Evolv Configuration Basic Response Example
  slug: evolv-configuration-basic-response-example
image: https://evolv.ai/favicon.ico
layout: provider
modified: '2026-08-13'
name: Evolv
nav: Providers
network: true
overview: 'Evolv is listed with 1 API on the [APIs.io](https://apis.io/) network: Participant API. Tagged areas include Experimentation, Optimization, Personalization, A/B Testing, and Machine Learning.


  Evolv''s developer surface includes documentation, CLI, authentication, sandbox, changelog, and 18 more developer resources.'
plans:
- name: Evolv Plans Pricing
  plan_count: 0
  slug: evolv-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Evolv Rate Limits
  slug: evolv-rate-limits
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.43
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 66.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 27.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evolv/evolv-2026-07-25T213820.png
security:
- kind: authentication
  name: Evolv Authentication
  slug: evolv-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Evolv Domain Security
  slug: evolv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: evolv-allocate-participant
  slug: evolv-allocate-participant
  url: https://artifacts.apis.io/evolv/skills/evolv-allocate-participant.md
- name: evolv-offline-preallocations
  slug: evolv-offline-preallocations
  url: https://artifacts.apis.io/evolv/skills/evolv-offline-preallocations.md
- name: evolv-record-events
  slug: evolv-record-events
  url: https://artifacts.apis.io/evolv/skills/evolv-record-events.md
slug: evolv
tags:
- Experimentation
- Optimization
- Personalization
- A/B Testing
- Machine Learning
- Conversion Rate Optimization
- Experience Optimization
- Analytics
- Company
website: https://www.evolv.ai
---
