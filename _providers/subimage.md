---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 2
  name: Subimage Agentic Access
  operation_count: 179
  slug: subimage-agentic-access
  summary_line: 179 operations · 62 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote HTTP Model Context Protocol server that gives AI assistants such as Claude Code, Codex CLI and Cursor role-scoped access to Subimage findings, rules, issues, vulnerabilities, attack-path scenar
  name: Subimage MCP Server
  slug: subimage-mcp-server
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Manage the custom Cypher queries that run after each ingestion.
  name: Subimage Analysis API
  slug: subimage-analysis-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Manage machine-to-machine API keys and graph credentials.
  name: Subimage API Keys API
  slug: subimage-api-keys-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Explore and simulate paths an attacker can take through the graph.
  name: Subimage Attack Path API
  slug: subimage-attack-path-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Read the tenant's audit trail of user and agent actions.
  name: Subimage Audit API
  slug: subimage-audit-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Configure what SubImage ingests, the outposts it reaches private sources through, and when each configuration runs.
  name: Subimage Configurations API
  slug: subimage-configurations-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Manage the credentials configurations use to reach your providers.
  name: Subimage Credentials API
  slug: subimage-credentials-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Route issues to the ticketing and messaging tools your team uses.
  name: Subimage Destinations API
  slug: subimage-destinations-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Query security rules, findings, and compliance results.
  name: Subimage Findings API
  slug: subimage-findings-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Search normalized assets discovered across connected providers.
  name: Subimage Inventory API
  slug: subimage-inventory-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Work with SubImage's prioritized security issue queue.
  name: Subimage Issues API
  slug: subimage-issues-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Choose which sources may create canonical User and Device nodes.
  name: Subimage Ontology API
  slug: subimage-ontology-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Inspect the outpost agents connected to your tailnet and the workload identities they join with.
  name: Subimage Outposts API
  slug: subimage-outposts-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Export owner recommendations and record owner decisions.
  name: Subimage Ownership API
  slug: subimage-ownership-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Query the tenant graph and inspect its schema.
  name: Subimage Query API
  slug: subimage-query-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Define and inspect the resource scopes used across SubImage.
  name: Subimage Scopes API
  slug: subimage-scopes-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Search across discovered assets and security data.
  name: Subimage Search API
  slug: subimage-search-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Read and update tenant-level settings.
  name: Subimage Tenant API
  slug: subimage-tenant-api
- baseURL: https://{tenant}.subimage.io
  baseurl_source: declared
  description: Inspect CVEs, affected assets, packages, and remediation work.
  name: Subimage Vulnerabilities API
  slug: subimage-vulnerabilities-api
artifact_total: 41
asyncapis:
- description: ''
  name: Subimage Webhooks
  slug: subimage-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/subimage/agentic-access/subimage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subimage-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/subimage/rules/subimage-rules.yml
  title: ''
  type: Spectral
  url: rules/subimage-rules.yml
- group: design
  href: https://artifacts.apis.io/subimage/json-ld/subimage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/subimage-context.jsonld
- group: design
  href: https://artifacts.apis.io/subimage/vocabulary/subimage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subimage-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/subimage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subimage/asyncapi/subimage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/subimage-webhooks.yml
- group: design
  href: https://artifacts.apis.io/subimage/data-model/subimage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/subimage-data-model.yml
- group: design
  href: https://artifacts.apis.io/subimage/conventions/subimage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subimage-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.subimage.io:443/trust
- group: auth
  title: ''
  type: Security
  url: https://www.subimage.io/trust/vulnerability-disclosure
- group: operate
  href: https://artifacts.apis.io/subimage/lifecycle/subimage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/subimage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/subimage/lifecycle/subimage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/subimage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/subimage/errors/subimage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subimage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subimage/conformance/subimage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subimage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subimage/llms/subimage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subimage-llms.txt
- group: build
  href: https://artifacts.apis.io/subimage/mcp/subimage-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/subimage-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/subimage/mcp/subimage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/subimage-mcp.yml
- group: auth
  href: https://artifacts.apis.io/subimage/well-known/subimage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/subimage-security.txt
- group: agent
  href: https://artifacts.apis.io/subimage/well-known/subimage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subimage-well-known.yml
- group: other
  href: https://artifacts.apis.io/subimage/hosts/subimage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/subimage-hosts.yml
- group: build
  href: https://artifacts.apis.io/subimage/integrations/subimage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/subimage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/subimage/vendors/subimage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/subimage-vendors.yml
- group: build
  href: https://artifacts.apis.io/subimage/packages/subimage-packages.yml
  title: ''
  type: SDKs
  url: packages/subimage-packages.yml
- group: build
  href: https://artifacts.apis.io/subimage/packages/subimage-packages.yml
  title: ''
  type: Packages
  url: packages/subimage-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.subimage.io
- group: auth
  href: https://artifacts.apis.io/subimage/scopes/subimage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/subimage-scopes.yml
- group: auth
  href: https://artifacts.apis.io/subimage/authentication/subimage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subimage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/subimage/security/subimage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/subimage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/subimage/security/subimage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/subimage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/subimage/security/subimage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subimage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.subimage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.subimage.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.subimage.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.subimage.io/docs/getting_started
- group: operate
  title: ''
  type: Support
  url: https://www.subimage.io/support
- group: company
  title: ''
  type: Blog
  url: https://www.subimage.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/subimagesec
- group: commercial
  title: ''
  type: Pricing
  url: https://www.subimage.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.subimage.io/trust/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.subimage.io/trust/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.subimage.io/trust/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.subimage.io/trust/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.subimage.io/docs/deployment/data_protection
created: '2026-12-23'
description: Subimage is a Y Combinator-backed cloud security company that builds a security graph of an organization's cloud, identity, code and SaaS estate on top of Cartography, the open-source CNCF asset-graph project its founders maintain. The platform prioritizes issues, manages vulnerabilities, discovers attack paths, runs compliance frameworks and custom Cypher rules, and ships an investigation agent. Developers reach it through a public REST API (OpenAPI 3.1, OAuth 2.0 client-credentials M2M tokens), a remote MCP server with OAuth and device-flow sign-in, and a public Agent Skills marketplace. Deployments are dedicated per customer as SaaS, BYOC, or BYOC with Private Graph.
image: https://www.subimage.io/og/default.png
json_schemas:
- name: CredentialResponse
  property_count: 18
  slug: subimage-credential-response
- name: CVEDetailResponse
  property_count: 26
  slug: subimage-cvedetail-response
- name: InventorySummaryResponse
  property_count: 23
  slug: subimage-inventory-summary-response
- name: IssueResponse
  property_count: 19
  slug: subimage-issue-response
- name: OwnerDecisionResponse
  property_count: 17
  slug: subimage-owner-decision-response
- name: SubImageRuleDetailResponse
  property_count: 30
  slug: subimage-sub-image-rule-detail-response
jsonld:
- class_count: 120
  name: Subimage Context
  property_count: 331
  slug: subimage-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.subimage.io over streamable HTTP requiring OAuth; 27 tools listed.
  name: Subimage HTTP MCP Server
  slug: subimage-http-mcp-server
modified: '2026-12-24'
name: Subimage
nav: Providers
network: true
overview: 'Subimage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Analysis API, API Keys API, Attack Path API, and 16 more. Tagged areas include Company, Cloud Security, Security Graph, Attack Path Analysis, and Vulnerability Management.


  The Subimage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Subimage''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Subimage Plans Pricing
  plan_count: 0
  slug: subimage-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Subimage Rate Limits
  slug: subimage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Subimage API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 9
  slug: subimage-rules
scopes:
- name: Subimage Scopes
  scope_count: 4
  slug: subimage-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.12
      facet: regulatory
      mean: 15.1
      score: 55.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Subimage Authentication
  slug: subimage-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Subimage Domain Security
  slug: subimage-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Subimage Vulnerability Disclosure
  slug: subimage-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Subimage Trust Center
  slug: subimage-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: subimage-investigate-cve
  slug: subimage-investigate-cve
  url: https://artifacts.apis.io/subimage/skills/subimage-investigate-cve.md
- name: subimage-manage-custom-rule
  slug: subimage-manage-custom-rule
  url: https://artifacts.apis.io/subimage/skills/subimage-manage-custom-rule.md
- name: subimage-review-attack-paths
  slug: subimage-review-attack-paths
  url: https://artifacts.apis.io/subimage/skills/subimage-review-attack-paths.md
- name: subimage-triage-issues
  slug: subimage-triage-issues
  url: https://artifacts.apis.io/subimage/skills/subimage-triage-issues.md
slug: subimage
tags:
- Company
- Cloud Security
- Security Graph
- Attack Path Analysis
- Vulnerability Management
- CSPM
- Identity Security
- MCP
- Agent Skills
- Neo4j
website: https://www.subimage.io/
---
