---
access_model:
  confidence: high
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
  - rate-limits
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: MCP server (npm @arkwarden/mcp, stdio; optionally self-hosted over HTTP as arkwarden-mcp-http) that connects a coding agent to an ArkWarden Cloud account to read repository findings, the public Terraf
  name: ArkWarden Cloud MCP Server
  slug: arkwarden-cloud-mcp
- description: 'Hosted, read-only MCP server on ArkWarden Cloud for questions about the estate graphs a customer''s repositories have sent (tools inventory, change_impact, query and snapshot_info), with the same data '
  name: ArkWarden Graph MCP Server
  slug: arkwarden-graph-mcp
- description: Local MCP server shipped in the @arkwarden/refactor package that scans, validates, plans and refactors the Terraform in one working directory from an MCP client such as Claude Code, Cursor or Windsurf
  name: ArkWarden Refactor MCP Server (local)
  slug: arkwarden-refactor-mcp
- baseURL: https://arkwarden.io
  baseurl_source: declared
  description: ArkWarden API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: ArkWarden API
  slug: arkwarden-io-api
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/arkwarden-io/rate-limits/arkwarden-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arkwarden-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arkwarden-io/plans/arkwarden-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arkwarden-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/rules/arkwarden-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arkwarden-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/json-ld/arkwarden-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arkwarden-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arkwarden-io/vocabulary/arkwarden-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arkwarden-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arkwarden-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/data-model/arkwarden-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arkwarden-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/arkwarden-io/cli/arkwarden-io-cli.yml
  title: ''
  type: CLI
  url: cli/arkwarden-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/arkwarden-io/changelog/arkwarden-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arkwarden-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/conventions/arkwarden-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arkwarden-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arkwarden-io/authentication/arkwarden-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arkwarden-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/lifecycle/arkwarden-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arkwarden-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/errors/arkwarden-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arkwarden-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arkwarden-io/conformance/arkwarden-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arkwarden-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/arkwarden-io/mcp/arkwarden-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arkwarden-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arkwarden-io/mcp/arkwarden-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arkwarden-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/arkwarden-io/well-known/arkwarden-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arkwarden-io-security.txt
- group: agent
  href: https://artifacts.apis.io/arkwarden-io/well-known/arkwarden-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arkwarden-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arkwarden-io/hosts/arkwarden-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arkwarden-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/arkwarden-io/integrations/arkwarden-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arkwarden-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arkwarden-io/vendors/arkwarden-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arkwarden-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/arkwarden-io/packages/arkwarden-io-packages.yml
  title: ''
  type: SDKs
  url: packages/arkwarden-io-packages.yml
- group: build
  href: https://artifacts.apis.io/arkwarden-io/packages/arkwarden-io-packages.yml
  title: ''
  type: Packages
  url: packages/arkwarden-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://arkwarden.io/security
- group: company
  title: ''
  type: Website
  url: https://arkwarden.io/
- group: docs
  title: ''
  type: Documentation
  url: https://arkwarden.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/arkwarden-io/arkwarden-import/blob/74e85c750b137e714e7e09e2f98c28111a1e804734b946c509ca27bc4bf2bfbf/docs/reference/services.md
- group: start
  title: ''
  type: GettingStarted
  url: https://arkwarden.io/docs/import
- group: operate
  title: ''
  type: ChangeLog
  url: https://arkwarden.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arkwarden-io
- group: start
  title: ''
  type: Login
  url: https://arkwarden.io/login
- group: start
  title: ''
  type: SignUp
  url: https://arkwarden.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://arkwarden.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arkwarden.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arkwarden.io/terms
- group: operate
  title: ''
  type: Support
  url: https://arkwarden.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://arkwarden.io/faq
- group: company
  title: ''
  type: Partners
  url: https://arkwarden.io/partners
- group: build
  title: ''
  type: Integrations
  url: https://arkwarden.io/integrations
- group: auth
  href: https://artifacts.apis.io/arkwarden-io/security/arkwarden-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arkwarden-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arkwarden-io/security/arkwarden-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arkwarden-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arkwarden-io/security/arkwarden-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arkwarden-io-domain-security.yml
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://arkwarden.io/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arkwarden.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://arkwarden.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://arkwarden.io/docs/data-residency
created: '2026-12-24'
description: ArkWarden (operated by ArkWarden Ltd, a company registered in England and Wales) builds open-core tooling that imports console-built AWS, Azure and Google Cloud infrastructure into Terraform or OpenTofu and refactors existing Terraform through reviewable pull requests in the customer's own CI, with signed compliance evidence mapped to UK and EU frameworks (Cyber Essentials, ISO 27001, NCSC CAF, NIS2, DORA). Its agent surfaces are a local MCP server for scanning and planning Terraform, an MCP server for ArkWarden Cloud findings, health scores and evidence, and a hosted, token-gated MCP and SQL endpoint for ArkWarden Graph estate queries.
image: https://arkwarden.io/en/opengraph-image/card?165ca7c42f75814d
json_schemas:
- name: arkwarden-graph answer, v1
  property_count: 16
  slug: arkwarden-io-graph-answer-v1.schema
- name: arkwarden-graph edge, v1
  property_count: 7
  slug: arkwarden-io-graph-edge-v1.schema
- name: arkwarden-graph node, v1
  property_count: 18
  slug: arkwarden-io-graph-node-v1.schema
- name: arkwarden-graph snapshot manifest, v1
  property_count: 13
  slug: arkwarden-io-graph-snapshot-v1.schema
- name: arkwarden-graph source, v1
  property_count: 14
  slug: arkwarden-io-graph-source-v1.schema
- name: PostApiV1GraphQueryResponse
  property_count: 1
  slug: arkwarden-io-post-api-v1-graph-query-response
jsonld:
- class_count: 1
  name: Arkwarden Io Context
  property_count: 1
  slug: arkwarden-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at arkwarden.io requiring an API key; 50 tools listed.
  name: ArkWarden MCP servers
  slug: arkwarden-mcp-servers
modified: '2026-12-24'
name: ArkWarden
nav: Providers
network: true
overview: 'ArkWarden is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure as Code, Terraform, OpenTofu, and Cloud Security.


  The ArkWarden catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArkWarden''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, signup flow, and 39 more developer resources.'
plans:
- name: ArkWarden Plans Pricing
  plan_count: 4
  slug: arkwarden-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: ArkWarden Rate Limits
  slug: arkwarden-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: ArkWarden API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: arkwarden-io-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.29
      facet: regulatory
      mean: 15.1
      score: 50.4
      weight: 0.15
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 67.4
    discoverability: 83.3
    operational_transparency: 57.1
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
    score: 50.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ArkWarden Authentication
  slug: arkwarden-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ArkWarden Domain Security
  slug: arkwarden-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ArkWarden Vulnerability Disclosure
  slug: arkwarden-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ArkWarden Trust Center
  slug: arkwarden-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: arkwarden-graph
  slug: arkwarden-io-graph
  url: https://artifacts.apis.io/arkwarden-io/skills/arkwarden-io-graph.md
- name: arkwarden-import
  slug: arkwarden-io-import
  url: https://artifacts.apis.io/arkwarden-io/skills/arkwarden-io-import.md
- name: terraform-best-practices
  slug: arkwarden-io-terraform-best-practices
  url: https://artifacts.apis.io/arkwarden-io/skills/arkwarden-io-terraform-best-practices.md
slug: arkwarden-io
tags:
- Company
- Infrastructure as Code
- Terraform
- OpenTofu
- Cloud Security
- Compliance
- MCP
- DevOps
website: https://arkwarden.io/
---
