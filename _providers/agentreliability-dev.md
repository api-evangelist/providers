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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agent Reliability Agentic Access
  operation_count: 1
  slug: agentreliability-dev-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read-only API providing access to the Agent Reliability knowledge corpus and metrics.
  name: Agent Reliability API
  slug: agent-reliability-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/agentreliability-dev/agentic-access/agentreliability-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentreliability-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentreliability-dev/rules/agentreliability-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentreliability-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentreliability-dev/vocabulary/agentreliability-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentreliability-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentreliability-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentreliability-dev/conformance/agentreliability-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentreliability-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentreliability-dev/llms/agentreliability-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentreliability-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/agentreliability-dev/hosts/agentreliability-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentreliability-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentreliability-dev/vendors/agentreliability-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentreliability-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentreliability.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentreliability.dev/privacy
- group: auth
  href: https://artifacts.apis.io/agentreliability-dev/security/agentreliability-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentreliability-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentreliability.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://agentreliability.dev/openapi.json
- group: commercial
  href: https://artifacts.apis.io/agentreliability-dev/terms/agentreliability-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentreliability-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentreliability-dev/privacy/agentreliability-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentreliability-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentreliability-dev/eligibility/agentreliability-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentreliability-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentreliability-dev/ai-preferences/agentreliability-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentreliability-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentreliability-dev/data-license/agentreliability-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentreliability-dev-data-license.yml
created: '2026-11-01'
description: Agent Reliability provides testing, benchmarking, and auditing tools for autonomous AI agents. It offers a public knowledge corpus, open data, and APIs for accessing evidence, metrics, and evaluation results, supporting developers to improve agent reliability and transparency.
layout: provider
modified: '2026-11-01'
name: Agent Reliability
nav: Providers
network: true
overview: 'Agent Reliability is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Reliability, Benchmarking, and Testing.


  The Agent Reliability catalog on APIs.io includes 1 Spectral governance ruleset.


  Agent Reliability''s developer surface includes API reference and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Agent Reliability API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: agentreliability-dev-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 8.7
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentreliability-dev/agentreliability-dev-2026-12-08T091817.png
security:
- kind: domain-security
  name: Agent Reliability Domain Security
  slug: agentreliability-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-llms
  slug: agentreliability-dev-get-llms
  url: https://artifacts.apis.io/agentreliability-dev/skills/agentreliability-dev-get-llms.md
slug: agentreliability-dev
tags:
- Artificial Intelligence
- Agents
- Reliability
- Benchmarking
- Testing
website: https://agentreliability.dev/
---
