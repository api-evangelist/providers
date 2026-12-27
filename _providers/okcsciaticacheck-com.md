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
    mcp_server: documented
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
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Precision Care Chiropractic Agentic Access
  operation_count: 3
  slug: okcsciaticacheck-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://okcsciaticacheck.com
  baseurl_source: declared
  description: The Run Sciatica Information Check API from Precision Care Chiropractic — 1 operation(s) for run sciatica information check.
  name: Precision Care Chiropractic Run Sciatica Information Check API
  slug: okcsciaticacheck-com-run-sciatica-information-check-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/okcsciaticacheck-com/agentic-access/okcsciaticacheck-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/okcsciaticacheck-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/okcsciaticacheck-com/rules/okcsciaticacheck-com-rules.yml
  title: ''
  type: Spectral
  url: rules/okcsciaticacheck-com-rules.yml
- group: design
  href: https://artifacts.apis.io/okcsciaticacheck-com/json-ld/okcsciaticacheck-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/okcsciaticacheck-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/okcsciaticacheck-com/vocabulary/okcsciaticacheck-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/okcsciaticacheck-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/okcsciaticacheck-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/okcsciaticacheck-com/data-model/okcsciaticacheck-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/okcsciaticacheck-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/okcsciaticacheck-com/conformance/okcsciaticacheck-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okcsciaticacheck-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/okcsciaticacheck-com/llms/okcsciaticacheck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okcsciaticacheck-com-llms.txt
- group: build
  href: https://artifacts.apis.io/okcsciaticacheck-com/mcp/okcsciaticacheck-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/okcsciaticacheck-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/okcsciaticacheck-com/mcp/okcsciaticacheck-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okcsciaticacheck-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/okcsciaticacheck-com/well-known/okcsciaticacheck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okcsciaticacheck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/okcsciaticacheck-com/hosts/okcsciaticacheck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okcsciaticacheck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/okcsciaticacheck-com/vendors/okcsciaticacheck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okcsciaticacheck-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okcsciaticacheck.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://okcsciaticacheck.com/docs
- group: auth
  href: https://artifacts.apis.io/okcsciaticacheck-com/security/okcsciaticacheck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okcsciaticacheck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okcsciaticacheck.com/
created: '2026-11-19'
description: Precision Care Chiropractic provides conservative, evaluation‑first chiropractic care for disc, sciatica, lower back pain, and spinal decompression in Oklahoma City. The OKC Disc & Sciatica Next‑Step Checker offers a free, plain‑language brief to guide patients on next steps, emphasizing education and non‑invasive treatment options.
image: https://okcsciaticacheck.com/og-image.png
json_schemas:
- name: SciaticaInformationCheckInputs
  property_count: 7
  slug: okcsciaticacheck-com-sciatica-information-check-inputs
- name: SciaticaInformationCheckResult
  property_count: 16
  slug: okcsciaticacheck-com-sciatica-information-check-result
jsonld:
- class_count: 2
  name: Okcsciaticacheck Com Context
  property_count: 23
  slug: okcsciaticacheck-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at okcsciaticacheck.com.
  name: Precision Care Chiropractic MCP Server
  slug: okcsciaticacheck-com-mcp-yml
modified: '2026-11-19'
name: Precision Care Chiropractic
nav: Providers
network: true
overview: 'Precision Care Chiropractic publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Run Sciatica Information Check API. Tagged areas include Healthcare, Chiropractic, Back Pain, Sciatica, and Oklahoma.


  The Precision Care Chiropractic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Precision Care Chiropractic''s developer surface includes API reference and 16 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Precision Care Chiropractic API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: okcsciaticacheck-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 12.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Precision Care Chiropractic Domain Security
  slug: okcsciaticacheck-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: run-sciatica-information-check
  slug: okcsciaticacheck-com-run-sciatica-information-check
  url: https://artifacts.apis.io/okcsciaticacheck-com/skills/okcsciaticacheck-com-run-sciatica-information-check.md
slug: okcsciaticacheck-com
tags:
- Healthcare
- Chiropractic
- Back Pain
- Sciatica
- Oklahoma
website: https://okcsciaticacheck.com/
---
