---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Gecko Security Agentic Access
  operation_count: 36
  slug: gecko-security-agentic-access
  summary_line: 36 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Applications API from Gecko Security, for applications.
  name: Gecko Security Applications API
  slug: gecko-security-applications-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Integrations API from Gecko Security, for integrations.
  name: Gecko Security Integrations API
  slug: gecko-security-integrations-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Releases API from Gecko Security, for releases.
  name: Gecko Security Releases API
  slug: gecko-security-releases-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Repositories API from Gecko Security, for repositories.
  name: Gecko Security Repositories API
  slug: gecko-security-repositories-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Scans API from Gecko Security, for scans.
  name: Gecko Security Scans API
  slug: gecko-security-scans-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Schedules API from Gecko Security, for schedules.
  name: Gecko Security Schedules API
  slug: gecko-security-schedules-api
- baseURL: https://app.gecko.security/api/v1
  baseurl_source: declared
  description: The Vulnerabilities API from Gecko Security, for vulnerabilities.
  name: Gecko Security Vulnerabilities API
  slug: gecko-security-vulnerabilities-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/gecko-security/agentic-access/gecko-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gecko-security-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gecko-security/rate-limits/gecko-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gecko-security-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gecko-security/plans/gecko-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gecko-security-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/rules/gecko-security-rules.yml
  title: ''
  type: Spectral
  url: rules/gecko-security-rules.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/json-ld/gecko-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gecko-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/gecko-security/vocabulary/gecko-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gecko-security-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gecko-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/data-model/gecko-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gecko-security-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gecko-security/changelog/gecko-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gecko-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/conventions/gecko-security-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gecko-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/conventions/gecko-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gecko-security-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gecko-security/scopes/gecko-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gecko-security-scopes.yml
- group: operate
  href: https://artifacts.apis.io/gecko-security/lifecycle/gecko-security-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gecko-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/lifecycle/gecko-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gecko-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/errors/gecko-security-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gecko-security-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/errors/gecko-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gecko-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gecko-security/conformance/gecko-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gecko-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/gecko-security/overlays/gecko-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gecko-security-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gecko-security/llms/gecko-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gecko-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/gecko-security/llms/gecko-security-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gecko-security-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/gecko-security/mcp/gecko-security-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gecko-security-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gecko-security/mcp/gecko-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gecko-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gecko-security/well-known/gecko-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gecko-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/gecko-security/hosts/gecko-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gecko-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/gecko-security/integrations/gecko-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gecko-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gecko-security/vendors/gecko-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gecko-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/gecko-security/packages/gecko-security-packages.yml
  title: ''
  type: SDKs
  url: packages/gecko-security-packages.yml
- group: build
  href: https://artifacts.apis.io/gecko-security/packages/gecko-security-packages.yml
  title: ''
  type: Packages
  url: packages/gecko-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/gecko-security/authentication/gecko-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gecko-security-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gecko.security/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gecko.security/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.gecko.security/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gecko.security/docs/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.gecko.security/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.gecko.security/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gecko.security/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.gecko.security/contact
- group: start
  title: ''
  type: Login
  url: https://app.gecko.security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gecko-security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.gecko.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gecko.security/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gecko.security/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geckosec
- group: other
  title: ''
  type: X
  url: https://x.com/gecko_sec
- group: auth
  href: https://artifacts.apis.io/gecko-security/security/gecko-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gecko-security-domain-security.yml
created: '2026-12-16'
description: Gecko Security (Gecko) is a Y Combinator-backed application security company building an AI security engineer that scans GitHub and GitLab repositories for vulnerabilities an attacker can actually reach, shows the path from attacker-controlled input to the dangerous operation with a proof of concept, and ships fixes as pull requests that address whole vulnerability classes. It offers a v1 REST API for scans and findings, signed webhook events, MCP access for AI coding tools such as Claude Code, Cursor and Codex, and integrations with Jira, Slack, Linear and DefectDojo.
image: https://www.gecko.security/content/gecko-og-1200x630-1534c2aa-1200x630.png
json_schemas:
- name: Application
  property_count: 14
  slug: gecko-security-application
- name: CreateApplicationRequest
  property_count: 9
  slug: gecko-security-create-application-request
- name: CreateScanRequest
  property_count: 9
  slug: gecko-security-create-scan-request
- name: ScanAttackPaths
  property_count: 6
  slug: gecko-security-scan-attack-paths
- name: UpdateApplicationRequest
  property_count: 9
  slug: gecko-security-update-application-request
- name: Vulnerability
  property_count: 17
  slug: gecko-security-vulnerability
jsonld:
- class_count: 21
  name: Gecko Security Context
  property_count: 82
  slug: gecko-security-context
layout: provider
mcp_servers:
- description: Gecko's hosted, stateless Streamable HTTP MCP server, a thin transport in front of the same service boundary as the v1 REST API. It gives Claude, ChatGPT, Codex, Cursor, Devin and other MCP clients ro
  name: Gecko Security MCP Server
  slug: gecko-security-mcp-server
modified: '2026-12-16'
name: Gecko Security
nav: Providers
network: true
overview: 'Gecko Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Applications API, Integrations API, Releases API, and 4 more. Tagged areas include Company, Application Security, Artificial Intelligence, Code Scanning, and Vulnerability Management.


  The Gecko Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gecko Security''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Gecko Security Plans Pricing
  plan_count: 3
  slug: gecko-security-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Gecko Security Rate Limits
  slug: gecko-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Gecko Security API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 6
  slug: gecko-security-rules
scopes:
- name: Gecko Security Scopes
  scope_count: 17
  slug: gecko-security-scopes
  summary_line: 17 scopes
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.69
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gecko Security Authentication
  slug: gecko-security-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Gecko Security Domain Security
  slug: gecko-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: scan-and-review-findings
  slug: gecko-security-scan-and-review-findings
  url: https://artifacts.apis.io/gecko-security/skills/gecko-security-scan-and-review-findings.md
- name: schedule-recurring-scans
  slug: gecko-security-schedule-recurring-scans
  url: https://artifacts.apis.io/gecko-security/skills/gecko-security-schedule-recurring-scans.md
- name: triage-vulnerability
  slug: gecko-security-triage-vulnerability
  url: https://artifacts.apis.io/gecko-security/skills/gecko-security-triage-vulnerability.md
slug: gecko-security
tags:
- Company
- Application Security
- Artificial Intelligence
- Code Scanning
- Vulnerability Management
- DevSecOps
- Security
website: https://www.gecko.security/
---
