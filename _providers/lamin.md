---
access_model:
  confidence: medium
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 8.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Lamin Agentic Access
  operation_count: 103
  slug: lamin-agentic-access
  summary_line: 103 operations · 62 acting
api_count: 0
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.lamin.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.lamin.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/lamin/agentic-access/lamin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lamin-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lamin/plans/lamin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lamin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lamin/rules/lamin-rules.yml
  title: ''
  type: Spectral
  url: rules/lamin-rules.yml
- group: design
  href: https://artifacts.apis.io/lamin/json-ld/lamin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lamin-context.jsonld
- group: design
  href: https://artifacts.apis.io/lamin/vocabulary/lamin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lamin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lamin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lamin/data-model/lamin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lamin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lamin/changelog/lamin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lamin-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lamin.ai/
- group: auth
  href: https://artifacts.apis.io/lamin/authentication/lamin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lamin-authentication.yml
- group: design
  href: https://artifacts.apis.io/lamin/errors/lamin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lamin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lamin/conformance/lamin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lamin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lamin/llms/lamin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lamin-llms.txt
- group: agent
  href: https://artifacts.apis.io/lamin/mcp/lamin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lamin-mcp.yml
- group: other
  href: https://artifacts.apis.io/lamin/hosts/lamin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lamin-hosts.yml
- group: other
  href: https://artifacts.apis.io/lamin/vendors/lamin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lamin-vendors.yml
- group: build
  href: https://artifacts.apis.io/lamin/packages/lamin-packages.yml
  title: ''
  type: SDKs
  url: packages/lamin-packages.yml
- group: build
  href: https://artifacts.apis.io/lamin/packages/lamin-packages.yml
  title: ''
  type: Packages
  url: packages/lamin-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lamin.ai
- group: start
  title: ''
  type: Login
  url: https://lamin.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lamin.ai/changelog
- group: auth
  href: https://artifacts.apis.io/lamin/security/lamin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lamin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lamin/security/lamin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lamin.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lamin.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lamin.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lamin.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://lamin.ai/explore
- group: commercial
  title: ''
  type: Pricing
  url: https://lamin.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.lamin.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laminlabs
coverage:
  checked: '2026-12-20'
  detail: Docs at https://docs.lamin.ai/openapi.json return HTML instead of a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.lamin.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Lamin provides an open data platform enabling traceable, multimodal AI workflows. It offers a lineage‑native, format‑agnostic lakehouse for agents and teams, supporting biological data formats and registries. Users can query, manage, and version datasets with fine‑grained permissions, while maintaining audit logs and SOC 2 compliance. The platform integrates with popular tools via Python and R SDKs, and includes a Model Context Protocol for agent interactions. Lamin aims to improve reproducibility and data governance in life‑science and AI research.
image: https://lamin.ai/lamin-og-image.png
jsonld:
- class_count: 78
  name: Lamin Context
  property_count: 137
  slug: lamin-context
layout: provider
mcp_servers:
- description: Remote MCP server at lamin.ai.
  name: Lamin MCP Server
  slug: lamin-mcp-yml
modified: '2026-12-20'
name: Lamin
nav: Providers
network: true
overview: 'Lamin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Lakehouse, Data Lineage, Metadata Management, Computational Biology, and AI Agents.


  The Lamin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lamin''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: Lamin Plans Pricing
  plan_count: 4
  slug: lamin-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Lamin API Rules
  rule_count: 52
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 15
  slug: lamin-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 17.5
    developer_ergonomics: 59.9
    discoverability: 58.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Lamin Authentication
  slug: lamin-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lamin Domain Security
  slug: lamin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Lamin Trust Center
  slug: lamin-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 2
skills:
- name: lamin-storage-retrieve-file
  slug: lamin-storage-retrieve-file
  url: https://artifacts.apis.io/lamin/skills/lamin-storage-retrieve-file.md
- name: lamin-upload-create-get-artifact
  slug: lamin-upload-create-get-artifact
  url: https://artifacts.apis.io/lamin/skills/lamin-upload-create-get-artifact.md
slug: lamin
tags:
- Data Lakehouse
- Data Lineage
- Metadata Management
- Computational Biology
- AI Agents
- Security
website: https://lamin.ai
---
