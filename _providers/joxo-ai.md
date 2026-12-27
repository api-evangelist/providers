---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Joxo platform, documented at https://joxo.ai/docs/api
  name: Joxo API
  slug: api
- description: 'Joxo API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Joxo API
  slug: joxo-ai-api
artifact_total: 7
asyncapis:
- description: ''
  name: Joxo Ai Webhooks
  slug: joxo-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/joxo-ai/plans/joxo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joxo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/joxo-ai/rules/joxo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/joxo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/joxo-ai/vocabulary/joxo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/joxo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/joxo-ai/asyncapi/joxo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/joxo-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/joxo-ai/changelog/joxo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/joxo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/joxo-ai/conformance/joxo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joxo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joxo-ai/llms/joxo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joxo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/joxo-ai/a2a/joxo-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/joxo-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/joxo-ai/well-known/joxo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joxo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/joxo-ai/well-known/joxo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joxo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/joxo-ai/hosts/joxo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joxo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/joxo-ai/vendors/joxo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joxo-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://joxo.ai/status
- group: auth
  title: ''
  type: Security
  url: https://joxo.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://joxo.ai/news
- group: start
  title: ''
  type: Login
  url: https://joxo.ai/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://joxo.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://joxo.ai/blog
- group: auth
  href: https://artifacts.apis.io/joxo-ai/security/joxo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/joxo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joxo-ai/security/joxo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joxo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joxo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://joxo.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://joxo.ai/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://joxo.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joxo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joxo.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://joxo.ai/support
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://joxo.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://joxo.ai/api/mcp
  - status: 200
    url: https://joxo.ai/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Joxo provides a collaborative AI‑powered workspace that lets development teams create, share, and manage AI coding agents. The platform enables agents to assist each other, handle tasks across multiple devices, and integrate with popular tools like Claude, ChatGPT, GitHub, and more. Teams can approve agent actions, monitor activity, and scale agent fleets for enterprise use, all through a unified web and mobile interface.
image: https://joxo.ai/og-v4.png
layout: provider
modified: '2026-11-13'
name: Joxo
nav: Providers
network: true
overview: 'Joxo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Workspace, Enterprise, and Security.


  The Joxo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Joxo''s developer surface includes changelog, engineering blog, documentation, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Joxo Plans Pricing
  plan_count: 6
  slug: joxo-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Joxo API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: joxo-ai-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    base: 38.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.8
    developer_ergonomics: 34.2
    discoverability: 67.9
    operational_transparency: 45.2
  previous_composite: 41.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joxo-ai/joxo-ai-2026-12-08T222219.png
security:
- kind: domain-security
  name: Joxo Domain Security
  slug: joxo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Joxo Vulnerability Disclosure
  slug: joxo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: joxo-ai
tags:
- AI Agents
- Workspace
- Enterprise
- Security
website: https://joxo.ai/
---
