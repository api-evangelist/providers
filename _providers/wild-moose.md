---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Wild Moose Agentic Access
  operation_count: 3
  slug: wild-moose-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server on the Wild Moose documentation host that lets agents search the Wild Moose docs, browse the docs filesystem read-only and submit documentation feedback. It does not call the Executi
  name: Wild Moose Docs MCP Server
  slug: wild-moose-docs-mcp
- baseURL: https://api.wildmoose.ai
  baseurl_source: declared
  description: The Playbook Execution API from Wild Moose, for playbook execution.
  name: Wild Moose Playbook Execution API
  slug: wild-moose-playbook-execution-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/wild-moose/agentic-access/wild-moose-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wild-moose-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wild-moose/rate-limits/wild-moose-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wild-moose-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/rules/wild-moose-rules.yml
  title: ''
  type: Spectral
  url: rules/wild-moose-rules.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/json-ld/wild-moose-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wild-moose-context.jsonld
- group: design
  href: https://artifacts.apis.io/wild-moose/vocabulary/wild-moose-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wild-moose-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wild-moose/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/data-model/wild-moose-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wild-moose-data-model.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/conventions/wild-moose-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wild-moose-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wildmoose.ai/
- group: auth
  href: https://artifacts.apis.io/wild-moose/authentication/wild-moose-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wild-moose-authentication.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/lifecycle/wild-moose-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wild-moose-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/errors/wild-moose-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wild-moose-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wild-moose/conformance/wild-moose-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wild-moose-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wild-moose/llms/wild-moose-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wild-moose-llms.txt
- group: other
  href: https://artifacts.apis.io/wild-moose/a2a/wild-moose-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wild-moose-a2a.yml
- group: build
  href: https://artifacts.apis.io/wild-moose/mcp/wild-moose-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wild-moose-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wild-moose/mcp/wild-moose-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wild-moose-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wild-moose/well-known/wild-moose-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wild-moose-well-known.yml
- group: other
  href: https://artifacts.apis.io/wild-moose/hosts/wild-moose-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wild-moose-hosts.yml
- group: build
  href: https://artifacts.apis.io/wild-moose/integrations/wild-moose-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wild-moose-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wild-moose/vendors/wild-moose-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wild-moose-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.wildmoose.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wildmoose.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wildmoose.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wildmoose.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.wildmoose.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wildmoose.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wildmoose.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wildmoose.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.wildmoose.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://www.wildmoose.ai/integrations
- group: operate
  title: ''
  type: Support
  url: https://www.wildmoose.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wildmoose.ai/book-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wild-moose-ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wildmoose.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/wild-moose/security/wild-moose-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wild-moose-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wild-moose/security/wild-moose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wild-moose-domain-security.yml
created: '2026-12-24'
description: Wild Moose is an AI SRE platform that investigates production alerts across logs, metrics, traces and code, delivering AI-generated root cause analysis, alert enrichment, deduplication and suggested mitigations into Slack and Microsoft Teams. Its Execution API lets teams trigger playbook-based debugging agents programmatically from CI/CD pipelines or custom alerting systems. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/673321a9408a76b8c4b4d0c2/6af25e5eac25d66324ceb6b6_og-wildmoose-2026-v4.jpg
json_schemas:
- name: BatchPlaybookExecutionInput
  property_count: 3
  slug: wild-moose-batch-playbook-execution-input
- name: PlaybookExecutionInput
  property_count: 0
  slug: wild-moose-playbook-execution-input
- name: PlaybookExecutionResult
  property_count: 6
  slug: wild-moose-playbook-execution-result
- name: PlaybookInfo
  property_count: 3
  slug: wild-moose-playbook-info
jsonld:
- class_count: 9
  name: Wild Moose Context
  property_count: 23
  slug: wild-moose-context
layout: provider
mcp_servers:
- description: Remote MCP server published on the Wild Moose documentation host (Mintlify-hosted). It exposes documentation search and a read-only docs filesystem, not the Execution API itself. A tools/list call ret
  name: Wild Moose Docs MCP
  slug: wild-moose-docs-mcp
modified: '2026-12-24'
name: Wild Moose
nav: Providers
network: true
overview: 'Wild Moose publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Playbook Execution API, and 1 more. Tagged areas include Company, AI SRE, Incident Response, Observability, and Root Cause Analysis.


  The Wild Moose catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wild Moose''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 30 more developer resources.'
plans:
- name: Wild Moose Plans Pricing
  plan_count: 0
  slug: wild-moose-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Wild Moose Rate Limits
  slug: wild-moose-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Wild Moose API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: wild-moose-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 71.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wild Moose Authentication
  slug: wild-moose-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wild Moose Domain Security
  slug: wild-moose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wild Moose Trust Center
  slug: wild-moose-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: wild-moose-batch-investigate-issues
  slug: wild-moose-batch-investigate-issues
  url: https://artifacts.apis.io/wild-moose/skills/wild-moose-batch-investigate-issues.md
- name: wild-moose-investigate-a-production-issue
  slug: wild-moose-investigate-a-production-issue
  url: https://artifacts.apis.io/wild-moose/skills/wild-moose-investigate-a-production-issue.md
slug: wild-moose
tags:
- Company
- AI SRE
- Incident Response
- Observability
- Root Cause Analysis
- DevOps
- Artificial Intelligence
- Alerting
website: https://www.wildmoose.ai/
---
