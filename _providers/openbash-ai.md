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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OpenBash AI Agentic Access
  operation_count: 5
  slug: openbash-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://openbash.ai
  baseurl_source: declared
  description: The Changelog API from OpenBash AI — 1 operation(s) for changelog.
  name: OpenBash AI Changelog API
  slug: openbash-ai-changelog-api
- baseURL: https://openbash.ai
  baseurl_source: declared
  description: The Exec API from OpenBash AI — 1 operation(s) for exec.
  name: OpenBash AI Exec API
  slug: openbash-ai-exec-api
- baseURL: https://openbash.ai
  baseurl_source: declared
  description: The Programs API from OpenBash AI — 3 operation(s) for programs.
  name: OpenBash AI Programs API
  slug: openbash-ai-programs-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/openbash-ai/vocabulary/openbash-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openbash-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openbash-ai/data-model/openbash-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openbash-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/openbash-ai/agentic-access/openbash-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openbash-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openbash-ai/rules/openbash-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/openbash-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/openbash-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://openbash.ai/contact
- group: design
  href: https://artifacts.apis.io/openbash-ai/errors/openbash-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openbash-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openbash-ai/conformance/openbash-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openbash-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openbash-ai/llms/openbash-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openbash-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/openbash-ai/well-known/openbash-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openbash-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/openbash-ai/well-known/openbash-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openbash-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/openbash-ai/hosts/openbash-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openbash-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/openbash-ai/security/openbash-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openbash-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openbash-ai/security/openbash-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbash-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openbash.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://openbash.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openbash.ai/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://openbash.ai/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://openbash.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://openbash.ai/signup
created: '2026-11-19'
description: OpenBash AI provides a programmable MCP server exposing primary data sources such as clinical trials, SEC filings, customs records, rentals, and search rankings via a bash‑style command interface. Users can query data over HTTP, SSH, or MCP, receiving JSON line streams with rich metadata. The service is usage‑based, requires an API key for authentication, and offers a single exec endpoint that runs commands composed of built‑in programs, enabling flexible data extraction without subscription plans.
json_schemas:
- name: ExecRequest
  property_count: 0
  slug: openbash-ai-exec-request
- name: ExecResponse
  property_count: 0
  slug: openbash-ai-exec-response
- name: Program
  property_count: 0
  slug: openbash-ai-program
- name: ProgramSummary
  property_count: 0
  slug: openbash-ai-program-summary
layout: provider
modified: '2026-11-19'
name: OpenBash AI
nav: Providers
network: true
overview: 'OpenBash AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Changelog API, Exec API, and Programs API. Tagged areas include Data, MCP, Bash, and PrimaryData.


  The OpenBash AI catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenBash AI''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 15 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OpenBash AI API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 1
  slug: openbash-ai-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 34.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OpenBash AI Domain Security
  slug: openbash-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OpenBash AI Vulnerability Disclosure
  slug: openbash-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getting-started
  slug: openbash-ai-getting_started
  url: https://artifacts.apis.io/openbash-ai/skills/openbash-ai-getting_started.md
slug: openbash-ai
tags:
- Data
- MCP
- Bash
- PrimaryData
website: https://openbash.ai/
---
