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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Safety Over Silence Agentic Access
  operation_count: 2
  slug: soschecklist-net-agentic-access
  summary_line: 2 operations · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://soschecklist.net
  baseurl_source: declared
  description: The Run Student Safety Checklist API from Safety Over Silence — 1 operation(s) for run student safety checklist.
  name: Safety Over Silence Run Student Safety Checklist API
  slug: soschecklist-net-run-student-safety-checklist-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/soschecklist-net/agentic-access/soschecklist-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soschecklist-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/soschecklist-net/rules/soschecklist-net-rules.yml
  title: ''
  type: Spectral
  url: rules/soschecklist-net-rules.yml
- group: design
  href: https://artifacts.apis.io/soschecklist-net/json-ld/soschecklist-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soschecklist-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/soschecklist-net/vocabulary/soschecklist-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soschecklist-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/soschecklist-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/soschecklist-net/data-model/soschecklist-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soschecklist-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/soschecklist-net/errors/soschecklist-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soschecklist-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soschecklist-net/conformance/soschecklist-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soschecklist-net-conformance.yml
- group: build
  href: https://artifacts.apis.io/soschecklist-net/mcp/soschecklist-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/soschecklist-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/soschecklist-net/mcp/soschecklist-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soschecklist-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/soschecklist-net/hosts/soschecklist-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soschecklist-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/soschecklist-net/vendors/soschecklist-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soschecklist-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soschecklist-net/security/soschecklist-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soschecklist-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soschecklist.net/
- group: docs
  title: ''
  type: Documentation
  url: https://soschecklist.net/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://soschecklist.net/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://soschecklist.net/student-protection-readiness-checklist
- group: operate
  title: ''
  type: Support
  url: https://soschecklist.net/contact
- group: company
  title: ''
  type: Blog
  url: https://soschecklist.net/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soschecklist.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soschecklist.net/privacy
created: '2026-11-25'
description: Safety Over Silence provides a student protection readiness checklist and resources to help parents navigate school-related safety concerns. The platform offers structured decision support, guidance, and a free readiness checklist to empower families with clarity and actionable steps when dealing with bullying, drug concerns, or other school incidents.
image: https://soschecklist.net/og-image.png
json_schemas:
- name: ChecklistInput
  property_count: 1
  slug: soschecklist-net-checklist-input
- name: ChecklistResult
  property_count: 9
  slug: soschecklist-net-checklist-result
jsonld:
- class_count: 4
  name: Soschecklist Net Context
  property_count: 12
  slug: soschecklist-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at soschecklist.net.
  name: Safety Over Silence MCP Server
  slug: soschecklist-net-mcp-yml
modified: '2026-11-25'
name: Safety Over Silence
nav: Providers
network: true
overview: 'Safety Over Silence publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Run Student Safety Checklist API. Tagged areas include Education, Parenting, Safety, Checklist, and Mental Health.


  The Safety Over Silence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Safety Over Silence''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Safety Over Silence API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: soschecklist-net-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 36.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Safety Over Silence Domain Security
  slug: soschecklist-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: soschecklist-net-run-student-safety-checklist
  slug: soschecklist-net-run-student-safety-checklist
  url: https://artifacts.apis.io/soschecklist-net/skills/soschecklist-net-run-student-safety-checklist.md
slug: soschecklist-net
tags:
- Education
- Parenting
- Safety
- Checklist
- Mental Health
website: https://soschecklist.net/
---
