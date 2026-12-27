---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://governance.borean.dev
  baseurl_source: declared
  description: 'REST API for the Borea Org Governance Plane: create a workspace, fetch or update a signed org policy, ingest scan reports (Borea JSON or SARIF 2.1.0) and compute run-over-run deltas, manage repository'
  name: Borea Governance Plane API
  slug: borea-governance-api
- description: Unified MCP server run locally over stdio with `borea mcp`, exposing read-only tools to scan paths or in-memory content, return safe fix diffs, explain and list rules, diff OpenAPI/Protobuf specs, ver
  name: Borea MCP Server
  slug: borea-mcp-server
artifact_total: 22
asyncapis:
- description: ''
  name: Borean Dev Webhooks
  slug: borean-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/borean-dev/plans/borean-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/borean-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/rules/borean-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/borean-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/json-ld/borean-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/borean-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/borean-dev/vocabulary/borean-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/borean-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/borean-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/asyncapi/borean-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/borean-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/data-model/borean-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/borean-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/borean-dev/cli/borean-dev-cli.yml
  title: ''
  type: CLI
  url: cli/borean-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/borean-dev/changelog/borean-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/borean-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/conventions/borean-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/borean-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/borean-dev/authentication/borean-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/borean-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://governance.borean.dev/health
- group: design
  href: https://artifacts.apis.io/borean-dev/lifecycle/borean-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/borean-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/errors/borean-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/borean-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/borean-dev/conformance/borean-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/borean-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/borean-dev/llms/borean-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/borean-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/borean-dev/mcp/borean-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/borean-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/borean-dev/mcp/borean-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/borean-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/borean-dev/hosts/borean-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/borean-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/borean-dev/integrations/borean-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/borean-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/borean-dev/vendors/borean-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/borean-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/borean-dev/packages/borean-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/borean-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/borean-dev/packages/borean-dev-packages.yml
  title: ''
  type: Packages
  url: packages/borean-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://borean.dev/
- group: auth
  href: https://artifacts.apis.io/borean-dev/security/borean-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/borean-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://borean.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://borean.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://governance.borean.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://borean.dev/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://borean.dev/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/borean-dev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/borean-dev/borea
- group: operate
  title: ''
  type: Support
  url: https://github.com/borean-dev/borea/discussions
- group: commercial
  title: ''
  type: Pricing
  url: https://borean.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://governance.borean.dev/workspace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://governance.borean.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://governance.borean.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/borean-dev/borea/releases
created: '2026-12-24'
description: Borea DevSecOps is a local-first DevSecOps, AI agent guardrail, auditing and compliance toolkit from borean.dev. It ships a native CLI, an MCP server listed in the Official MCP Registry as io.github.borean-dev/borea (local stdio), a GitHub Action, an Open VSX editor extension and a browser workbench of static engines covering MCP and agent skills, CI/CD supply chain, Terraform, Kubernetes, PostgreSQL, web/auth AppSec, TLS/DNS and API contracts. Its hosted Org Governance Plane at governance.borean.dev exposes a REST API for signed policy sync, scan ingestion and deltas, expiring waivers, MCP lock registries, runtime receipts, SBOM/VEX, SCIM provisioning and compliance evidence exports (SOC 2, ISO 27001, HIPAA, PCI DSS, OSCAL).
image: https://borean.dev/mark.svg
json_schemas:
- name: GetApiPolicyResponse
  property_count: 3
  slug: borean-dev-get-api-policy-response
- name: GetApiWorkspaceMeResponse
  property_count: 4
  slug: borean-dev-get-api-workspace-me-response
- name: PostApiScansRequest
  property_count: 2
  slug: borean-dev-post-api-scans-request
- name: PostApiWaiversIdDecisionRequest
  property_count: 3
  slug: borean-dev-post-api-waivers-id-decision-request
- name: PostApiWaiversRequest
  property_count: 5
  slug: borean-dev-post-api-waivers-request
- name: PutApiPolicyResponse
  property_count: 2
  slug: borean-dev-put-api-policy-response
jsonld:
- class_count: 17
  name: Borean Dev Context
  property_count: 23
  slug: borean-dev-context
layout: provider
mcp_servers:
- description: MCP server; 9 tools listed.
  name: Borea DevSecOps MCP Server
  slug: io-github-borean-dev-borea
modified: '2026-12-24'
name: Borea DevSecOps
nav: Providers
network: true
overview: 'Borea DevSecOps is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Borea Governance Plane API, and 1 more. Tagged areas include Company, DevSecOps, Security, MCP, and AI Agents.


  The Borea DevSecOps catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Borea DevSecOps'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 31 more developer resources.'
plans:
- name: Borea DevSecOps Plans Pricing
  plan_count: 4
  slug: borean-dev-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Borea DevSecOps Rate Limits
  slug: borean-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Borea DevSecOps API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: borean-dev-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 50.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 69.8
    discoverability: 63.3
    operational_transparency: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Borea DevSecOps Authentication
  slug: borean-dev-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Borea DevSecOps Domain Security
  slug: borean-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Borea DevSecOps Trust Center
  slug: borean-dev-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: borea-security
  slug: borean-dev-borea-security
  url: https://artifacts.apis.io/borean-dev/skills/borean-dev-borea-security.md
- name: borean-dev-export-compliance-evidence
  slug: borean-dev-export-compliance-evidence
  url: https://artifacts.apis.io/borean-dev/skills/borean-dev-export-compliance-evidence.md
- name: borean-dev-ingest-scan-and-review-delta
  slug: borean-dev-ingest-scan-and-review-delta
  url: https://artifacts.apis.io/borean-dev/skills/borean-dev-ingest-scan-and-review-delta.md
- name: borean-dev-manage-waivers
  slug: borean-dev-manage-waivers
  url: https://artifacts.apis.io/borean-dev/skills/borean-dev-manage-waivers.md
- name: borean-dev-mcp-lock-registry
  slug: borean-dev-mcp-lock-registry
  url: https://artifacts.apis.io/borean-dev/skills/borean-dev-mcp-lock-registry.md
slug: borean-dev
tags:
- Company
- DevSecOps
- Security
- MCP
- AI Agents
- Compliance
- Static Analysis
- Governance
- CLI
website: https://borean.dev/
---
