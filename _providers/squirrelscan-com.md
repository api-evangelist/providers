---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: squirrelscan Agentic Access
  operation_count: 19
  slug: squirrelscan-com-agentic-access
  summary_line: 19 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.squirrelscan.com
  baseurl_source: declared
  description: Create and track cloud audit runs (`agent_runs`).
  name: squirrelscan Audits API
  slug: squirrelscan-com-audits-api
- baseURL: https://api.squirrelscan.com
  baseurl_source: declared
  description: Read the active organization's credit balance and pricing.
  name: squirrelscan Credits API
  slug: squirrelscan-com-credits-api
- baseURL: https://api.squirrelscan.com
  baseurl_source: declared
  description: Read organization details and membership.
  name: squirrelscan Organizations API
  slug: squirrelscan-com-organizations-api
- baseURL: https://api.squirrelscan.com
  baseurl_source: declared
  description: Publish, list, and manage audit reports.
  name: squirrelscan Reports API
  slug: squirrelscan-com-reports-api
- baseURL: https://api.squirrelscan.com
  baseurl_source: declared
  description: The audit rule catalogue, for building `enabledRulePatterns` and `disabledRulePatterns`.
  name: squirrelscan Rules API
  slug: squirrelscan-com-rules-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/squirrelscan-com/agentic-access/squirrelscan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/squirrelscan-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/squirrelscan-com/plans/squirrelscan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/squirrelscan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/rules/squirrelscan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/squirrelscan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/json-ld/squirrelscan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/squirrelscan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/vocabulary/squirrelscan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/squirrelscan-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/squirrelscan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/data-model/squirrelscan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/squirrelscan-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/squirrelscan-com/cli/squirrelscan-com-cli.yml
  title: ''
  type: CLI
  url: cli/squirrelscan-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/authentication/squirrelscan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squirrelscan-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/errors/squirrelscan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/squirrelscan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/squirrelscan-com/conformance/squirrelscan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/squirrelscan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/squirrelscan-com/llms/squirrelscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squirrelscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/squirrelscan-com/mcp/squirrelscan-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/squirrelscan-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/well-known/squirrelscan-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squirrelscan-com-security.txt
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/well-known/squirrelscan-com-nutshop-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squirrelscan-com-nutshop-security.txt
- group: agent
  href: https://artifacts.apis.io/squirrelscan-com/well-known/squirrelscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squirrelscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/squirrelscan-com/hosts/squirrelscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squirrelscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/squirrelscan-com/vendors/squirrelscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/squirrelscan-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squirrelscan.com/terms
- group: operate
  title: ''
  type: Support
  url: https://squirrelscan.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.squirrelscan.com
- group: auth
  title: ''
  type: Security
  url: https://squirrelscan.com/blog/tag/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squirrelscan.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://squirrelscan.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squirrelscan
- group: operate
  title: ''
  type: ChangeLog
  url: https://squirrelscan.com/releases
- group: company
  title: ''
  type: Blog
  url: https://squirrelscan.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.squirrelscan.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.squirrelscan.com/
- group: docs
  title: ''
  type: APIReference
  url: https://squirrelscan.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/security/squirrelscan-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/squirrelscan-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/security/squirrelscan-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/squirrelscan-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/squirrelscan-com/security/squirrelscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squirrelscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squirrelscan.com/
created: '2026-11-25'
description: Squirrelscan provides a website QA tool that audits sites for SEO, performance, security, accessibility, and agent experience issues. It offers cloud audits with a free tier and paid plans, integrates with AI coding agents, and supplies detailed fix recommendations. The service is open source (MIT) and can be run locally via a simple install script, requiring no account for basic usage.
image: https://squirrelscan.com/og-image.png?v=4
json_schemas:
- name: AuditComparison
  property_count: 11
  slug: squirrelscan-com-audit-comparison
- name: AuditRunReport
  property_count: 2
  slug: squirrelscan-com-audit-run-report
- name: AuditRun
  property_count: 28
  slug: squirrelscan-com-audit-run
- name: CreateAuditRunRequest
  property_count: 7
  slug: squirrelscan-com-create-audit-run-request
- name: EntityMapResponse
  property_count: 9
  slug: squirrelscan-com-entity-map-response
- name: OrganizationDetail
  property_count: 4
  slug: squirrelscan-com-organization-detail
jsonld:
- class_count: 37
  name: Squirrelscan Com Context
  property_count: 187
  slug: squirrelscan-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.squirrelscan.com requiring an API key.
  name: squirrelscan MCP Server
  slug: squirrelscan-com-mcp-yml
modified: '2026-11-25'
name: squirrelscan
nav: Providers
network: true
overview: 'squirrelscan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audits API, Credits API, Organizations API, and 2 more. Tagged areas include Company, QA, SEO, Performance, and Security.


  The squirrelscan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  squirrelscan''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 27 more developer resources.'
plans:
- name: squirrelscan Plans Pricing
  plan_count: 4
  slug: squirrelscan-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: squirrelscan API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 5
    warn: 4
  slug: squirrelscan-com-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: squirrelscan Authentication
  slug: squirrelscan-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: squirrelscan Domain Security
  slug: squirrelscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: squirrelscan Vulnerability Disclosure
  slug: squirrelscan-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: squirrelscan Trust Center
  slug: squirrelscan-com-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: squirrelscan-com-manage-organization-logo
  slug: squirrelscan-com-manage-organization-logo
  url: https://artifacts.apis.io/squirrelscan-com/skills/squirrelscan-com-manage-organization-logo.md
- name: squirrelscan-com-publish-and-retrieve-report
  slug: squirrelscan-com-publish-and-retrieve-report
  url: https://artifacts.apis.io/squirrelscan-com/skills/squirrelscan-com-publish-and-retrieve-report.md
- name: squirrelscan-com-run-audit-and-get-report
  slug: squirrelscan-com-run-audit-and-get-report
  url: https://artifacts.apis.io/squirrelscan-com/skills/squirrelscan-com-run-audit-and-get-report.md
slug: squirrelscan-com
tags:
- Company
- QA
- SEO
- Performance
- Security
- Accessibility
website: https://squirrelscan.com/
---
