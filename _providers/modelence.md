---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/modelence/rate-limits/modelence-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modelence-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modelence/plans/modelence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modelence-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/modelence/cli/modelence-cli.yml
  title: ''
  type: CLI
  url: cli/modelence-cli.yml
- group: agent
  href: https://artifacts.apis.io/modelence/llms/modelence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelence-llms.txt
- group: other
  href: https://artifacts.apis.io/modelence/a2a/modelence-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/modelence-a2a.yml
- group: auth
  href: https://artifacts.apis.io/modelence/well-known/modelence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modelence-security.txt
- group: agent
  href: https://artifacts.apis.io/modelence/well-known/modelence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modelence-well-known.yml
- group: other
  href: https://artifacts.apis.io/modelence/hosts/modelence-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/modelence-hosts.yml
- group: other
  href: https://artifacts.apis.io/modelence/vendors/modelence-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/modelence-vendors.yml
- group: build
  href: https://artifacts.apis.io/modelence/packages/modelence-packages.yml
  title: ''
  type: SDKs
  url: packages/modelence-packages.yml
- group: build
  href: https://artifacts.apis.io/modelence/packages/modelence-packages.yml
  title: ''
  type: Packages
  url: packages/modelence-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modelence.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modelence.com/
- group: auth
  title: ''
  type: Security
  url: https://modelence.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modelence.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://modelence.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://modelence.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.modelence.com/api-reference/modelence
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.modelence.com/deploy/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.modelence.com/
- group: auth
  href: https://artifacts.apis.io/modelence/security/modelence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modelence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/modelence/security/modelence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modelence.com
coverage:
  checked: '2026-12-22'
  detail: Provider documentation pages return JavaScript-rendered error pages preventing machine parsing.
  evidence:
  - status: 200
    url: https://modelence.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Modelence provides a production cloud platform that automates app deployment on AWS. It enables developers to generate full‑stack, production‑ready applications from prompts using Claude Code, Cursor or Codex, handling authentication, databases, scaling and monitoring automatically. The service offers an App Builder for creating code with built‑in auth and database integrations, and a platform overview that details deployment pipelines, monitoring, and scaling features, all aimed at accelerating cloud development without manual infrastructure setup.
image: https://modelence.com/og-image.png
layout: provider
modified: '2026-12-22'
name: Modelence
nav: Providers
network: true
overview: 'Modelence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Deployment Platform, Backend-as-a-Service, Managed Database, Auto-Scaling, and Monitoring.


  Modelence''s developer surface includes CLI, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Modelence Plans Pricing
  plan_count: 5
  slug: modelence-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 8
  name: Modelence Rate Limits
  slug: modelence-rate-limits
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 32.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 51.0
    catalog_earned_first_party: 24.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 52.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Modelence Domain Security
  slug: modelence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Modelence Vulnerability Disclosure
  slug: modelence-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: modelence
tags:
- Deployment Platform
- Backend-as-a-Service
- Managed Database
- Auto-Scaling
- Monitoring
- Cloud Infrastructure
website: https://modelence.com
---
