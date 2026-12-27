---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: false
    markdown_negotiation: true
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
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic API for CI/CD integration.
  name: Enoki External API
  slug: enoki-external-api
artifact_total: 6
asyncapis:
- description: ''
  name: Enokilabs Ai Webhooks
  slug: enokilabs-ai-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enokilabs.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enokilabs.ai/api-reference
- group: commercial
  href: https://artifacts.apis.io/enokilabs-ai/plans/enokilabs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enokilabs-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/enokilabs-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/enokilabs-ai/asyncapi/enokilabs-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enokilabs-ai-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://enokilabs.ai/trust
- group: auth
  href: https://artifacts.apis.io/enokilabs-ai/authentication/enokilabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enokilabs-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/enokilabs-ai/conformance/enokilabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enokilabs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enokilabs-ai/llms/enokilabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enokilabs-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/enokilabs-ai/a2a/enokilabs-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/enokilabs-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/enokilabs-ai/well-known/enokilabs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enokilabs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/enokilabs-ai/hosts/enokilabs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enokilabs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/enokilabs-ai/vendors/enokilabs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enokilabs-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enokilabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enokilabs.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://enokilabs.ai/press
- group: other
  title: ''
  type: Leadership
  url: https://enokilabs.ai/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.enokilabs.ai`
- group: auth
  href: https://artifacts.apis.io/enokilabs-ai/security/enokilabs-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enokilabs-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enokilabs-ai/security/enokilabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enokilabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enokilabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enokilabs.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://enokilabs.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://enokilabs.ai/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enokilabs.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enokilabs.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.enokilabs.ai/openapi.json
  - status: null
    url: https://docs.enokilabs.ai/mcp
  - status: 401
    url: https://api.enokilabs.ai/mcp
  - status: 200
    url: https://enokilabs.ai/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Enoki Labs provides automated security and safety testing for AI agents. Their platform automatically attacks AI agents to uncover vulnerabilities, demonstrates exploit paths, and verifies remediation. Enoki aims to help developers secure AI-driven applications by offering free tests, detailed reports, and a comprehensive API for integration into development pipelines.
image: https://enokilabs.ai/brand/og-image.png
layout: provider
modified: '2026-11-06'
name: Enoki Labs
nav: Providers
network: true
overview: 'Enoki Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Testing, Automation, and Platform.


  The Enoki Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Enoki Labs'' developer surface includes getting-started guide, API reference, authentication, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Enoki Labs Plans Pricing
  plan_count: 3
  slug: enokilabs-ai-plans-pricing
random_paper: 39
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 52.8
    discoverability: 76.8
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.2
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enoki Labs Authentication
  slug: enokilabs-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enoki Labs Domain Security
  slug: enokilabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Enoki Labs Trust Center
  slug: enokilabs-ai-trust-center
  summary_line: ISO 27001, GDPR
slug: enokilabs-ai
tags:
- Artificial Intelligence
- Security
- Testing
- Automation
- Platform
website: https://enokilabs.ai/
---
