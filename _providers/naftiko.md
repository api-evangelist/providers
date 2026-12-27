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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    mcp_server: documented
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
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://naftiko.io/
- group: docs
  title: ''
  type: Documentation
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/
- group: docs
  title: ''
  type: APIReference
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/installation/
- group: build
  href: https://artifacts.apis.io/naftiko/cli/naftiko-cli.yml
  title: ''
  type: CLI
  url: cli/naftiko-cli.yml
- group: build
  title: ''
  type: CLI
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/guide/cli/
- group: docs
  href: https://artifacts.apis.io/naftiko/json-schema/naftiko-ikanos-capability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/naftiko-ikanos-capability-schema.json
- group: design
  href: https://artifacts.apis.io/naftiko/rules/naftiko-ikanos-ruleset.yml
  title: ''
  type: Rules
  url: rules/naftiko-ikanos-ruleset.yml
- group: other
  title: ''
  type: Glossary
  url: https://naftiko.io/resources/glossary
- group: build
  href: https://artifacts.apis.io/naftiko/packages/naftiko-packages.yml
  title: ''
  type: Packages
  url: packages/naftiko-packages.yml
- group: agent
  href: https://artifacts.apis.io/naftiko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/naftiko/conventions/naftiko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naftiko-conventions.yml
- group: design
  href: https://artifacts.apis.io/naftiko/conformance/naftiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naftiko-conformance.yml
- group: design
  href: https://artifacts.apis.io/naftiko/lifecycle/naftiko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/naftiko-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/releases/
- group: operate
  href: https://artifacts.apis.io/naftiko/changelog/naftiko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/naftiko-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/naftiko/ikanos/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://shipyard.naftiko.io/ikanos/1.0.0-beta3/roadmap/
- group: commercial
  href: https://artifacts.apis.io/naftiko/plans/naftiko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naftiko-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://naftiko.io/platform/editions/
- group: operate
  href: https://artifacts.apis.io/naftiko/rate-limits/naftiko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/naftiko-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/naftiko/security/naftiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naftiko-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/naftiko
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/naftiko/ikanos
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/naftiko/polychro
- group: other
  title: ''
  type: OpenSource
  url: https://naftiko.io/community/open-source/
- group: operate
  title: ''
  type: Support
  url: https://naftiko.io/company/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://naftiko.io/community/
- group: company
  title: ''
  type: Blog
  url: https://naftiko.io/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://naftiko.io/feed.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naftiko.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naftiko.io/legal/privacy/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/naftiko/polychro/blob/3e2e37bb9cebc846f3f204bd4eda7072b0b34063/modules/polychro-rulesets/src/main/resources/rulesets/openapi.yml
created: '2026-08-17'
description: 'Naftiko builds spec-driven integration software for AI agents. Its two Apache 2.0 Java engines — Ikanos, a capability engine, and Polychro, a polyglot spec linter — let a team declare a slice of its business in a single YAML capability file and serve it simultaneously over MCP, Agent Skill, REST and a Control port without writing or compiling code. A capability consumes the HTTP APIs an organisation already has, structures their responses into clean JSON, then aggregates and orchestrates those operations into one governed contract for agents, applications and partners. Naftiko operates no hosted API of its own: it distributes software customers run on their own infrastructure, so this profile catalogs a published JSON Schema, a governance ruleset, a CLI, container images and Maven artifacts rather than endpoints and API keys. Four editions are published — Community (free forever, Apache 2.0), Developer and Team (managed hosting, in development) and Enterprise (Warden and Skipper,
  design partners) — none of them carrying a published price.'
image: https://naftiko.github.io/docs/images/logo/logo_full_color_512.png
json_schemas:
- name: Naftiko Ikanos Capability
  property_count: 7
  slug: naftiko-ikanos-capability
layout: provider
modified: '2026-08-17'
name: Naftiko
nav: Providers
network: true
overview: 'Naftiko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Data, API Integration, API Governance, and MCP.


  The Naftiko catalog on APIs.io includes 2 Spectral governance rulesets.


  Naftiko''s developer surface includes documentation, API reference, getting-started guide, CLI, changelog, pricing, support, and 26 more developer resources.'
plans:
- name: Naftiko Plans Pricing
  plan_count: 4
  slug: naftiko-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Naftiko Rate Limits
  slug: naftiko-rate-limits
rules:
- authorship: provider
  effective_rule_count: 33
  extends: []
  name: Naftiko — ikanos rules
  rule_count: 33
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 16
  slug: naftiko-ikanos-ruleset
- authorship: provider
  effective_rule_count: 13
  extends: []
  name: Naftiko — polychro rules
  rule_count: 13
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 13
  slug: naftiko-polychro-spectral-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 43.5
    catalog_earned_first_party: 12.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 48.3
    operational_transparency: 26.2
  previous_composite: 32.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naftiko/naftiko-2026-09-02T150721.png
security:
- kind: domain-security
  name: Naftiko Domain Security
  slug: naftiko-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: agents-shared skill discovery
  slug: naftiko-agents-shared-instructions
slug: naftiko
tags:
- Company
- Ai Data
- API Integration
- API Governance
- MCP
- Agent Skills
- Open Source
- Developer Tools
- API Specification
- Spec-Driven Integration
- Capability Engine
- API Linting
website: https://naftiko.io/
---
