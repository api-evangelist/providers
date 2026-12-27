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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: FactorGuide Agentic Access
  operation_count: 8
  slug: factorguide-io-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- description: The Diagnose API from FactorGuide — 1 operation(s) for diagnose.
  name: FactorGuide Diagnose API
  slug: factorguide-io-diagnose-api
- description: The Explain API from FactorGuide — 1 operation(s) for explain.
  name: FactorGuide Explain API
  slug: factorguide-io-explain-api
- description: The FactorGuide API from FactorGuide — 1 operation(s) for factorguide.
  name: FactorGuide Factor Guide API
  slug: factorguide-io-factorguide-api
- description: The Health API from FactorGuide — 1 operation(s) for health.
  name: FactorGuide Health API
  slug: factorguide-io-health-api
- description: The Llms.txt API from FactorGuide — 1 operation(s) for llms.txt.
  name: FactorGuide Llms.txt API
  slug: factorguide-io-llms-txt-api
- description: The Navigate API from FactorGuide — 1 operation(s) for navigate.
  name: FactorGuide Navigate API
  slug: factorguide-io-navigate-api
- description: The Report Outcome API from FactorGuide — 1 operation(s) for report outcome.
  name: FactorGuide Report Outcome API
  slug: factorguide-io-report-outcome-api
- description: The Submit Payment API from FactorGuide — 1 operation(s) for submit payment.
  name: FactorGuide Submit Payment API
  slug: factorguide-io-submit-payment-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/factorguide-io/agentic-access/factorguide-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factorguide-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/factorguide-io/rules/factorguide-io-rules.yml
  title: ''
  type: Spectral
  url: rules/factorguide-io-rules.yml
- group: design
  href: https://artifacts.apis.io/factorguide-io/json-ld/factorguide-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/factorguide-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/factorguide-io/vocabulary/factorguide-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/factorguide-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/factorguide-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/factorguide-io/data-model/factorguide-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factorguide-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/factorguide-io/errors/factorguide-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factorguide-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factorguide-io/conformance/factorguide-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factorguide-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factorguide-io/llms/factorguide-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factorguide-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/factorguide-io/mcp/factorguide-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/factorguide-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/factorguide-io/hosts/factorguide-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factorguide-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/factorguide-io/packages/factorguide-io-packages.yml
  title: ''
  type: SDKs
  url: packages/factorguide-io-packages.yml
- group: build
  href: https://artifacts.apis.io/factorguide-io/packages/factorguide-io-packages.yml
  title: ''
  type: Packages
  url: packages/factorguide-io-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bwana7
- group: auth
  href: https://artifacts.apis.io/factorguide-io/security/factorguide-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factorguide-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factorguide.io/
created: '2026-11-07'
description: FactorGuide tells AI agents which variable couplings are load-bearing and which can be safely ignored. Send a coupling matrix — no API key, no wallet, no account. Get zone counts, coupling diagnostics, and a calibrated risk assessment for free. Upgrade for full per-pair strategy.
image: https://factorguide.io/og-image.png
json_schemas:
- name: DiagnoseRequest
  property_count: 6
  slug: factorguide-io-diagnose-request
- name: DiagnoseResponse
  property_count: 11
  slug: factorguide-io-diagnose-response
- name: ExplainRequest
  property_count: 1
  slug: factorguide-io-explain-request
- name: NavigateRequest
  property_count: 13
  slug: factorguide-io-navigate-request
- name: NavigateResponse
  property_count: 22
  slug: factorguide-io-navigate-response
- name: OutcomeReport
  property_count: 8
  slug: factorguide-io-outcome-report
- name: SubmitPaymentRequest
  property_count: 2
  slug: factorguide-io-submit-payment-request
jsonld:
- class_count: 46
  name: Factorguide Io Context
  property_count: 185
  slug: factorguide-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at factorguide.io.
  name: FactorGuide MCP Server
  slug: factorguide-io-mcp-yml
modified: '2026-11-07'
name: FactorGuide
nav: Providers
network: true
overview: 'FactorGuide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Diagnose API, Explain API, Factor Guide API, and 5 more. Tagged areas include Artificial Intelligence, Decision Intelligence, Risk Assessment, and Coupling-Matrix.


  The FactorGuide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: FactorGuide API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: factorguide-io-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FactorGuide Authentication
  slug: factorguide-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: FactorGuide Domain Security
  slug: factorguide-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: navigate
  slug: factorguide-io-navigate-skill
  url: https://artifacts.apis.io/factorguide-io/skills/factorguide-io-navigate-skill.md
slug: factorguide-io
tags:
- Artificial Intelligence
- Decision Intelligence
- Risk Assessment
- Coupling-Matrix
website: https://factorguide.io/
---
