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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Margin of Insight Agentic Access
  operation_count: 7
  slug: marginofinsight-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.marginofinsight.com/api/v1
  baseurl_source: declared
  description: Discovery metadata for SPT-based payments. There is no marginofinsight account on the agent path — the operator authorizes the agent via Stripe Link; tokens are introspected and charged in-line.
  name: Margin of Insight Account API
  slug: marginofinsight-com-account-api
- baseURL: https://app.marginofinsight.com/api/v1
  baseurl_source: declared
  description: Coverage universe management. All coverage endpoints are free and require no auth.
  name: Margin of Insight Coverage API
  slug: marginofinsight-com-coverage-api
- baseURL: https://app.marginofinsight.com/api/v1
  baseurl_source: declared
  description: Equity research endpoints. Free primer requires no auth. Fundamental ($1) and memo ($2) are paid per call via a Stripe Shared Payment Token bearer (spt_…). x402 autonomous agent payments are on the ro
  name: Margin of Insight Research API
  slug: marginofinsight-com-research-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/marginofinsight-com/capabilities/marginofinsight-com-capability-edges.yml
  title: Margin of Insight Business Capability Map
  type: CapabilityMap
  url: capabilities/marginofinsight-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marginofinsight-com/agentic-access/marginofinsight-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marginofinsight-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/rules/marginofinsight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/marginofinsight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/json-ld/marginofinsight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marginofinsight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/vocabulary/marginofinsight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marginofinsight-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marginofinsight-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/data-model/marginofinsight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marginofinsight-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/errors/marginofinsight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marginofinsight-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marginofinsight-com/conformance/marginofinsight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marginofinsight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marginofinsight-com/llms/marginofinsight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marginofinsight-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/marginofinsight-com/well-known/marginofinsight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marginofinsight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/marginofinsight-com/hosts/marginofinsight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginofinsight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marginofinsight-com/vendors/marginofinsight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marginofinsight-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marginofinsight-com/authentication/marginofinsight-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marginofinsight-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marginofinsight-com/security/marginofinsight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginofinsight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marginofinsight.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://marginofinsight.com/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Margin of Insight provides on‑demand Wall Street‑grade equity research for funds and individual fund managers. It offers sector coverage, pre‑ and post‑earnings analysis, updated financial models and daily stock screening via a structured JSON API that can be accessed by humans or AI agents. The service covers US‑listed SEC filers and charges per‑call for fundamentals ($1) and full memos ($2).
json_schemas:
- name: CoverageTicker
  property_count: 7
  slug: marginofinsight-com-coverage-ticker
- name: ResponseEnvelope
  property_count: 11
  slug: marginofinsight-com-response-envelope
jsonld:
- class_count: 6
  name: Marginofinsight Com Context
  property_count: 46
  slug: marginofinsight-com-context
layout: provider
modified: '2026-11-17'
name: Margin of Insight
nav: Providers
network: true
overview: 'Margin of Insight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Coverage API, and Research API. Tagged areas include Equity Research, Financial Data, AI Agents, and US‑Listed SEC Filers.


  The Margin of Insight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Margin of Insight''s developer surface includes authentication and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Margin of Insight API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 1
  slug: marginofinsight-com-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 20.6
      score: 10.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.2
    catalog_earned_first_party: 0.0
    catalog_gap: 62.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 13.4
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marginofinsight-com/marginofinsight-com-2026-12-08T230108.png
security:
- kind: authentication
  name: Margin of Insight Authentication
  slug: marginofinsight-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Margin of Insight Domain Security
  slug: marginofinsight-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: marginofinsight-com-coverage-request-flow
  slug: marginofinsight-com-coverage-request-flow
  url: https://artifacts.apis.io/marginofinsight-com/skills/marginofinsight-com-coverage-request-flow.md
slug: marginofinsight-com
tags:
- Equity Research
- Financial Data
- AI Agents
- US‑Listed SEC Filers
website: https://marginofinsight.com/
---
