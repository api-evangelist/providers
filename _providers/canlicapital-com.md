---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: canlicapital-com Agentic Access
  operation_count: 20
  slug: canlicapital-com-agentic-access
  summary_line: 20 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: A static, cacheable read API over a paper‑traded systematic record.
  name: Canli Capital Public Read API
  slug: canli-capital-public-read-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Chain API from canlicapital-com — 1 operation(s) for chain.
  name: canlicapital-com Chain API
  slug: canlicapital-com-chain-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  description: The Keys API from canlicapital-com — 2 operation(s) for keys.
  name: canlicapital-com Keys API
  slug: canlicapital-com-keys-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  description: The Receipts API from canlicapital-com — 2 operation(s) for receipts.
  name: canlicapital-com Receipts API
  slug: canlicapital-com-receipts-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Record API from canlicapital-com — 1 operation(s) for record.
  name: canlicapital-com Record API
  slug: canlicapital-com-record-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Research API from canlicapital-com — 1 operation(s) for research.
  name: canlicapital-com Research API
  slug: canlicapital-com-research-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Sleeves API from canlicapital-com — 1 operation(s) for sleeves.
  name: canlicapital-com Sleeves API
  slug: canlicapital-com-sleeves-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from canlicapital-com — 1 operation(s) for status.
  name: canlicapital-com Status API
  slug: canlicapital-com-status-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Trials API from canlicapital-com — 1 operation(s) for trials.
  name: canlicapital-com Trials API
  slug: canlicapital-com-trials-api
- baseURL: https://canlicapital.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Validate API from canlicapital-com — 10 operation(s) for validate.
  name: canlicapital-com Validate API
  slug: canlicapital-com-validate-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/canlicapital-com/capabilities/canlicapital-com-capability-edges.yml
  title: canlicapital-com Business Capability Map
  type: CapabilityMap
  url: capabilities/canlicapital-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/canlicapital-com/mcp/canlicapital-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/canlicapital-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/canlicapital-com/agentic-access/canlicapital-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/canlicapital-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/canlicapital-com/rules/canlicapital-com-rules.yml
  title: ''
  type: Spectral
  url: rules/canlicapital-com-rules.yml
- group: design
  href: https://artifacts.apis.io/canlicapital-com/json-ld/canlicapital-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/canlicapital-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/canlicapital-com/vocabulary/canlicapital-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/canlicapital-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/canlicapital-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/canlicapital-com/data-model/canlicapital-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/canlicapital-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/arhancanli/canlicapital/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/canlicapital-com/errors/canlicapital-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/canlicapital-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canlicapital-com/conformance/canlicapital-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canlicapital-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/canlicapital-com/llms/canlicapital-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canlicapital-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/canlicapital-com/well-known/canlicapital-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/canlicapital-com-security.txt
- group: agent
  href: https://artifacts.apis.io/canlicapital-com/well-known/canlicapital-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/canlicapital-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/canlicapital-com/hosts/canlicapital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canlicapital-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/canlicapital-com/vendors/canlicapital-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/canlicapital-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/arhancanli/canli-validation-mcp/releases/latest/download/canli-validation.mcpb
- group: auth
  href: https://artifacts.apis.io/canlicapital-com/authentication/canlicapital-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canlicapital-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/canlicapital-com/security/canlicapital-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/canlicapital-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/canlicapital-com/security/canlicapital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canlicapital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://canlicapital.com/
- group: docs
  title: ''
  type: Documentation
  url: https://canlicapital.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://canlicapital.com/api/v1/openapi
created: '2026-10-29'
description: Canli Capital provides financial data and quantitative tools for AI agents, offering a suite of datasets, calculators, and benchmark MCP servers. The platform enables developers to access company reference data, performance metrics, and research tools via a developer API. It emphasizes open data, transparent methodology, and robust validation processes for backtesting and financial analysis.
image: https://canlicapital.com/og.png
jsonld:
- class_count: 1
  name: Canlicapital Com Context
  property_count: 10
  slug: canlicapital-com-context
layout: provider
modified: '2026-10-29'
name: canlicapital-com
nav: Providers
network: true
overview: 'canlicapital-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Chain API, Keys API, Receipts API, and 7 more. Tagged areas include Finance, Data, Artificial Intelligence, Quantitative Tools, and Developer API.


  The canlicapital-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  canlicapital-com''s developer surface includes changelog, authentication, documentation, API reference, and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: canlicapital-com API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: canlicapital-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.2
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/canlicapital-com/canlicapital-com-2026-11-03T123127.png
security:
- kind: authentication
  name: canlicapital-com Authentication
  slug: canlicapital-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: canlicapital-com Domain Security
  slug: canlicapital-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: canlicapital-com Vulnerability Disclosure
  slug: canlicapital-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: canlicapital-com-validate-paper-evidence
  slug: canlicapital-com-validate-paper-evidence
  url: https://artifacts.apis.io/canlicapital-com/skills/canlicapital-com-validate-paper-evidence.md
slug: canlicapital-com
tags:
- Finance
- Data
- Artificial Intelligence
- Quantitative Tools
- Developer API
website: https://canlicapital.com/
---
