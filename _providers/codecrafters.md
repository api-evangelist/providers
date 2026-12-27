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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://codecrafters.io
  baseurl_source: declared
  description: CodeCrafters API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: CodeCrafters API
  slug: codecrafters-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/codecrafters/rules/codecrafters-rules.yml
  title: ''
  type: Spectral
  url: rules/codecrafters-rules.yml
- group: design
  href: https://artifacts.apis.io/codecrafters/vocabulary/codecrafters-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codecrafters-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/codecrafters/cli/codecrafters-cli.yml
  title: ''
  type: CLI
  url: cli/codecrafters-cli.yml
- group: design
  href: https://artifacts.apis.io/codecrafters/conformance/codecrafters-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codecrafters-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codecrafters/llms/codecrafters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codecrafters-llms.txt
- group: other
  href: https://artifacts.apis.io/codecrafters/a2a/codecrafters-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codecrafters-a2a.yml
- group: agent
  href: https://artifacts.apis.io/codecrafters/well-known/codecrafters-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codecrafters-well-known.yml
- group: other
  href: https://artifacts.apis.io/codecrafters/hosts/codecrafters-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codecrafters-hosts.yml
- group: other
  href: https://artifacts.apis.io/codecrafters/vendors/codecrafters-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codecrafters-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codecrafters.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codecrafters.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://codecrafters.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codecrafters-io
- group: company
  title: ''
  type: Blog
  url: https://codecrafters.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codecrafters.io/
- group: auth
  href: https://artifacts.apis.io/codecrafters/security/codecrafters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codecrafters-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codecrafters.io
created: '2026-12-14'
description: CodeCrafters provides programming challenges that let seasoned developers rebuild real-world systems such as Redis, Git, SQLite, Kafka, and others from scratch using their own IDEs. Participants push code via Git to receive instant feedback and can share their work on GitHub. The service targets professional developers seeking hands‑on learning of system internals, network protocols, and distributed architectures.
image: https://codecrafters.io/og-home.jpg
layout: provider
modified: '2026-12-14'
name: CodeCrafters
nav: Providers
network: true
overview: 'CodeCrafters is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Programming Challenges, Systems Programming, Open Source Learning, and Distributed Systems.


  The CodeCrafters catalog on APIs.io includes 1 Spectral governance ruleset.


  CodeCrafters'' developer surface includes CLI, pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: CodeCrafters Plans Pricing
  plan_count: 0
  slug: codecrafters-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: CodeCrafters API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: codecrafters-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 22.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CodeCrafters Domain Security
  slug: codecrafters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codecrafters
tags:
- Programming Challenges
- Systems Programming
- Open Source Learning
- Distributed Systems
website: https://codecrafters.io
---
