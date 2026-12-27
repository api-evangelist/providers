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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Lobu API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Lobu API
  slug: lobu-ai-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/lobu-ai/capabilities/lobu-ai-capability-edges.yml
  title: Lobu Business Capability Map
  type: CapabilityMap
  url: capabilities/lobu-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/lobu-ai/rules/lobu-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lobu-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lobu-ai/vocabulary/lobu-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lobu-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/lobu-ai/cli/lobu-ai-cli.yml
  title: ''
  type: CLI
  url: cli/lobu-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/lobu-ai/conformance/lobu-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lobu-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lobu-ai/llms/lobu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lobu-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lobu-ai/well-known/lobu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lobu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lobu-ai/hosts/lobu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lobu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lobu-ai/vendors/lobu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lobu-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lobu.ai/terms/
- group: operate
  title: ''
  type: Support
  url: https://lobu.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lobu.ai/privacy/
- group: other
  title: ''
  type: Leadership
  url: https://lobu.ai/for/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://lobu.ai/guides/security/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lobu.ai/developers/
- group: company
  title: ''
  type: Blog
  url: https://lobu.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://lobu.ai/reference/mcp/
- group: start
  title: ''
  type: GettingStarted
  url: https://lobu.ai/getting-started/automations/
- group: auth
  href: https://artifacts.apis.io/lobu-ai/security/lobu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lobu.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lobu.ai/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.lobu.ai/openapi.json
  - status: null
    url: https://app.lobu.ai/openapi.json
  - status: null
    url: https://legal.lobu.ai/openapi.json
  - status: 401
    url: https://api.lobu.ai/mcp
  - status: 401
    url: https://lobu.ai/mcp
  - status: 401
    url: https://app.lobu.ai/mcp
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Lobu is an open-source workspace that enables people and AI agents to share context, coordinate tasks, and build on each other's work. It provides tools for connecting services, maintaining knowledge, and running automations either self-hosted or via Lobu Cloud, allowing agents to operate collaboratively in multiplayer scenarios.
image: https://lobu.ai/lobu-og.png?v=0894b14f2432
layout: provider
modified: '2026-11-17'
name: Lobu
nav: Providers
network: true
overview: 'Lobu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Collaboration, Automation, and Workspace.


  The Lobu catalog on APIs.io includes 1 Spectral governance ruleset.


  Lobu''s developer surface includes CLI, support, documentation, engineering blog, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Lobu API Rules
  rule_count: 34
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 2
  slug: lobu-ai-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 59.8
    discoverability: 76.8
    operational_transparency: 0.0
  previous_composite: 29.2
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lobu-ai/lobu-ai-2026-12-08T225109.png
security:
- kind: domain-security
  name: Lobu Domain Security
  slug: lobu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lobu-ai
tags:
- Artificial Intelligence
- Open Source
- Collaboration
- Automation
- Workspace
website: https://lobu.ai/
---
