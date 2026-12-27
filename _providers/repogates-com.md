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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RepoGates provides a safety layer for AI agents with verification gates and tools. Documentation is available at https://repogates.com/docs/.
  name: RepoGates API
  slug: repogates-api
- baseURL: https://api.repogates.com
  baseurl_source: declared
  description: 'RepoGates API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RepoGates API
  slug: repogates-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/repogates-com/plans/repogates-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repogates-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/repogates-com/rules/repogates-com-rules.yml
  title: ''
  type: Spectral
  url: rules/repogates-com-rules.yml
- group: design
  href: https://artifacts.apis.io/repogates-com/json-ld/repogates-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repogates-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/repogates-com/vocabulary/repogates-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repogates-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/repogates-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/repogates-com/data-model/repogates-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repogates-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/repogates-com/changelog/repogates-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/repogates-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://repogates.com/terms.html
- group: design
  href: https://artifacts.apis.io/repogates-com/conformance/repogates-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repogates-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repogates-com/llms/repogates-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repogates-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/repogates-com/well-known/repogates-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/repogates-com-security.txt
- group: agent
  href: https://artifacts.apis.io/repogates-com/well-known/repogates-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repogates-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/repogates-com/hosts/repogates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repogates-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://repogates.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/repogates-com/security/repogates-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/repogates-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/repogates-com/security/repogates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repogates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repogates.com/
- group: docs
  title: ''
  type: Documentation
  url: https://repogates.com/docs/
- group: operate
  title: ''
  type: Roadmap
  url: https://repogates.com/roadmap.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repogates.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repogates.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://repogates.com/support.html
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://repogates.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: RepoGates provides a safety layer for AI agents by checking repositories, models, extensions, and skills before installation. It offers six verification gates covering browser checks, code analysis, MCP integration, deep scans, and terminal checks, ensuring that only trusted code runs. The platform aims to prevent malicious or vulnerable components from reaching production AI agents, supporting both free browser use and team plans with detailed documentation and roadmaps.
image: https://repogates.com/brand/assets/social/og-1200x630.png
json_schemas:
- name: GetClientsResponse
  property_count: 5
  slug: repogates-com-get-clients-response
jsonld:
- class_count: 1
  name: Repogates Com Context
  property_count: 5
  slug: repogates-com-context
layout: provider
modified: '2026-11-23'
name: RepoGates
nav: Providers
network: true
overview: 'RepoGates is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Agents, Installations, and Repository.


  The RepoGates catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RepoGates'' developer surface includes changelog, pricing, documentation, support, and 18 more developer resources.'
plans:
- name: RepoGates Plans Pricing
  plan_count: 3
  slug: repogates-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: RepoGates API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: repogates-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 20.2
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RepoGates Domain Security
  slug: repogates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RepoGates Vulnerability Disclosure
  slug: repogates-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: repogates-com
tags:
- Artificial Intelligence
- Security
- Agents
- Installations
- Repository
website: https://repogates.com/
---
