---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: RugShield Agentic Access
  operation_count: 10
  slug: getrugshield-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: The Advisors API from RugShield — 1 operation(s) for advisors.
  name: RugShield Advisors API
  slug: getrugshield-com-advisors-api
- description: The Docs API from RugShield — 1 operation(s) for docs.
  name: RugShield Docs API
  slug: getrugshield-com-docs-api
- description: The Health API from RugShield — 1 operation(s) for health.
  name: RugShield Health API
  slug: getrugshield-com-health-api
- description: The Jobs API from RugShield — 2 operation(s) for jobs.
  name: RugShield Jobs API
  slug: getrugshield-com-jobs-api
- description: The Llms.txt API from RugShield — 1 operation(s) for llms.txt.
  name: RugShield Llms.txt API
  slug: getrugshield-com-llms-txt-api
- description: The Risk Panel API from RugShield — 1 operation(s) for risk panel.
  name: RugShield Risk Panel API
  slug: getrugshield-com-risk-panel-api
- description: The Token Risk API from RugShield — 1 operation(s) for token risk.
  name: RugShield Token Risk API
  slug: getrugshield-com-token-risk-api
- description: The Trial API from RugShield — 1 operation(s) for trial.
  name: RugShield Trial API
  slug: getrugshield-com-trial-api
- description: The Tx Guard API from RugShield — 1 operation(s) for tx guard.
  name: RugShield Tx Guard API
  slug: getrugshield-com-tx-guard-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/getrugshield-com/capabilities/getrugshield-com-capability-edges.yml
  title: RugShield Business Capability Map
  type: CapabilityMap
  url: capabilities/getrugshield-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getrugshield-com/agentic-access/getrugshield-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getrugshield-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/rules/getrugshield-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getrugshield-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/json-ld/getrugshield-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getrugshield-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getrugshield-com/vocabulary/getrugshield-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getrugshield-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getrugshield-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/data-model/getrugshield-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getrugshield-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/conventions/getrugshield-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getrugshield-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/conventions/getrugshield-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getrugshield-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getrugshield-com/authentication/getrugshield-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getrugshield-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/errors/getrugshield-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getrugshield-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getrugshield-com/conformance/getrugshield-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getrugshield-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getrugshield-com/llms/getrugshield-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrugshield-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getrugshield-com/hosts/getrugshield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrugshield-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://getrugshield.com/docs/payment-client-guide
- group: docs
  title: ''
  type: APIReference
  url: https://getrugshield.com/docs
- group: auth
  href: https://artifacts.apis.io/getrugshield-com/security/getrugshield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrugshield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrugshield.com/
created: '2026-11-10'
description: RugShield provides Solana token and transaction risk assessment APIs, offering parallel independent advisor evaluations. Users can trial free token checks and access paid advisory services via USDC on Base or Solana, with transparent pricing and no account required.
image: https://getrugshield.com/og-rugshield.png
jsonld:
- class_count: 2
  name: Getrugshield Com Context
  property_count: 6
  slug: getrugshield-com-context
layout: provider
modified: '2026-11-10'
name: RugShield
nav: Providers
network: true
overview: 'RugShield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Advisors API, Docs API, Health API, and 6 more. Tagged areas include Fintech, Blockchain, Solana, and Risk Assessment.


  The RugShield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RugShield''s developer surface includes authentication, getting-started guide, API reference, and 15 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: RugShield API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 2
  slug: getrugshield-com-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.1
    developer_ergonomics: 32.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getrugshield-com/getrugshield-com-2026-12-08T212153.png
security:
- kind: authentication
  name: RugShield Authentication
  slug: getrugshield-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RugShield Domain Security
  slug: getrugshield-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: getrugshield-com-check-token-and-transaction
  slug: getrugshield-com-check-token-and-transaction
  url: https://artifacts.apis.io/getrugshield-com/skills/getrugshield-com-check-token-and-transaction.md
slug: getrugshield-com
tags:
- Fintech
- Blockchain
- Solana
- Risk Assessment
website: https://getrugshield.com/
---
