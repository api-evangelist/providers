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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.stele-ai.dev
  baseurl_source: declared
  description: Stele API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Stele API
  slug: stele-ai-dev-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/stele-ai-dev/plans/stele-ai-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stele-ai-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stele-ai-dev/rules/stele-ai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stele-ai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stele-ai-dev/vocabulary/stele-ai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stele-ai-dev-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/stele-ai-dev/cli/stele-ai-dev-cli.yml
  title: ''
  type: CLI
  url: cli/stele-ai-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/stele-ai-dev/conformance/stele-ai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stele-ai-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stele-ai-dev/llms/stele-ai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stele-ai-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/stele-ai-dev/well-known/stele-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stele-ai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/stele-ai-dev/well-known/stele-ai-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stele-ai-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stele-ai-dev/hosts/stele-ai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stele-ai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/stele-ai-dev/vendors/stele-ai-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stele-ai-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stele-ai.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://stele-ai.dev/support
- group: auth
  title: ''
  type: Security
  url: https://stele-ai.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stele-ai.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stele-ai.dev/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://stele-ai.dev/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/serkanyersen
- group: docs
  title: ''
  type: Documentation
  url: https://stele-ai.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://stele-ai.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://stele-ai.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/stele-ai-dev/security/stele-ai-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stele-ai-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stele-ai-dev/security/stele-ai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stele-ai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stele-ai.dev/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are static HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://stele-ai.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Stele provides shared memory for AI coding agents, enabling tools like Claude Code, Cursor, and Codex to read project decisions, progress, and errors, then continue work seamlessly. It offers a free forever plan with no credit card required, integrates with various AI agents, and aims to be an agentic ledger for collaborative development.
image: https://stele-ai.dev/og-image.png?v=3ae720ae
layout: provider
modified: '2026-11-26'
name: Stele
nav: Providers
network: true
overview: 'Stele is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coding Agents, Shared Memory, Developer Tools, MCP client, and CLI.


  The Stele catalog on APIs.io includes 1 Spectral governance ruleset.


  Stele''s developer surface includes CLI, support, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Stele Plans Pricing
  plan_count: 5
  slug: stele-ai-dev-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Stele API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: stele-ai-dev-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 37.2
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stele Domain Security
  slug: stele-ai-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stele Vulnerability Disclosure
  slug: stele-ai-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stele-ai-dev
tags:
- AI Coding Agents
- Shared Memory
- Developer Tools
- MCP client
- CLI
website: https://stele-ai.dev/
---
