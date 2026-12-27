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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kanbai Agentic Access
  operation_count: 4
  slug: kanbai-app-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://kanbai.app
  baseurl_source: declared
  description: The Sops API from Kanbai — 2 operation(s) for sops.
  name: Kanbai Sops API
  slug: kanbai-app-sops-api
- baseURL: https://kanbai.app
  baseurl_source: declared
  description: The Templates API from Kanbai — 2 operation(s) for templates.
  name: Kanbai Templates API
  slug: kanbai-app-templates-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/kanbai-app/agentic-access/kanbai-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kanbai-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kanbai-app/rules/kanbai-app-rules.yml
  title: ''
  type: Spectral
  url: rules/kanbai-app-rules.yml
- group: design
  href: https://artifacts.apis.io/kanbai-app/json-ld/kanbai-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kanbai-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/kanbai-app/vocabulary/kanbai-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanbai-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kanbai-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kanbai-app/data-model/kanbai-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kanbai-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/kanbai-app/errors/kanbai-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kanbai-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kanbai-app/conformance/kanbai-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanbai-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanbai-app/llms/kanbai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanbai-app-llms.txt
- group: build
  href: https://artifacts.apis.io/kanbai-app/mcp/kanbai-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kanbai-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kanbai-app/mcp/kanbai-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kanbai-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kanbai-app/well-known/kanbai-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kanbai-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kanbai-app/hosts/kanbai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanbai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanbai-app/vendors/kanbai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanbai-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kanbai.app/terms
- group: operate
  title: ''
  type: Support
  url: https://kanbai.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kanbai.app/privacy
- group: start
  title: ''
  type: Login
  url: https://kanbai.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://kanbai.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kanbai.app/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://kanbai.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/kanbai-app/security/kanbai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanbai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanbai.app/
created: '2026-11-13'
description: Kanbai is a project‑management platform that combines teams of people and AI agents to plan, execute, and track projects. It offers tools, templates, SOP libraries, and AI‑assisted features for risk assessment, estimation, and workflow automation. The service is operated by Bicycle LLC and provides a web interface for collaborative project planning.
image: https://kanbai.app/opengraph-image?a5283b50c4e92906
json_schemas:
- name: KanbaiGetSopOutput
  property_count: 1
  slug: kanbai-app-kanbai-get-sop-output
- name: KanbaiGetTemplateOutput
  property_count: 1
  slug: kanbai-app-kanbai-get-template-output
- name: KanbaiListSopsOutput
  property_count: 1
  slug: kanbai-app-kanbai-list-sops-output
- name: KanbaiListTemplatesOutput
  property_count: 1
  slug: kanbai-app-kanbai-list-templates-output
jsonld:
- class_count: 5
  name: Kanbai App Context
  property_count: 5
  slug: kanbai-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at kanbai.app.
  name: Kanbai MCP Server
  slug: kanbai-app-mcp-yml
modified: '2026-11-13'
name: Kanbai
nav: Providers
network: true
overview: 'Kanbai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Sops API and Templates API. Tagged areas include Company, Project Management, Artificial Intelligence, Collaboration, and Software-as-a-Service.


  The Kanbai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kanbai''s developer surface includes support, documentation, getting-started guide, API reference, and 19 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Kanbai API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: kanbai-app-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 26.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kanbai-app/kanbai-app-2026-12-08T222412.png
security:
- kind: domain-security
  name: Kanbai Domain Security
  slug: kanbai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: kanbai-app-public
  slug: kanbai-app-public
  url: https://artifacts.apis.io/kanbai-app/skills/kanbai-app-public.md
slug: kanbai-app
tags:
- Company
- Project Management
- Artificial Intelligence
- Collaboration
- Software-as-a-Service
website: https://kanbai.app/
---
