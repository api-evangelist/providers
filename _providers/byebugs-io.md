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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: ByeBugs Agentic Access
  operation_count: 50
  slug: byebugs-io-agentic-access
  summary_line: 50 operations · 28 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.byebugs.io
  baseurl_source: declared
  description: The Issues API from ByeBugs, for issues.
  name: ByeBugs Issues API
  slug: byebugs-io-issues-api
- baseURL: https://api.byebugs.io
  baseurl_source: declared
  description: The Members API from ByeBugs, for members.
  name: ByeBugs Members API
  slug: byebugs-io-members-api
- baseURL: https://api.byebugs.io
  baseurl_source: declared
  description: The Organization API from ByeBugs, for organization.
  name: ByeBugs Organization API
  slug: byebugs-io-organization-api
- baseURL: https://api.byebugs.io
  baseurl_source: declared
  description: The Projects API from ByeBugs, for projects.
  name: ByeBugs Projects API
  slug: byebugs-io-projects-api
- baseURL: https://api.byebugs.io
  baseurl_source: declared
  description: The Teams API from ByeBugs, for teams.
  name: ByeBugs Teams API
  slug: byebugs-io-teams-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/byebugs-io/agentic-access/byebugs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/byebugs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/byebugs-io/rate-limits/byebugs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/byebugs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/byebugs-io/plans/byebugs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/byebugs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/rules/byebugs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/byebugs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/json-ld/byebugs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/byebugs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/byebugs-io/vocabulary/byebugs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/byebugs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/byebugs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/data-model/byebugs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/byebugs-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/conventions/byebugs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/byebugs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/lifecycle/byebugs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/byebugs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/errors/byebugs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/byebugs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/byebugs-io/conformance/byebugs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/byebugs-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/byebugs-io/overlays/byebugs-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/byebugs-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/byebugs-io/llms/byebugs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byebugs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/byebugs-io/mcp/byebugs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/byebugs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/byebugs-io/mcp/byebugs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/byebugs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/byebugs-io/hosts/byebugs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/byebugs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/byebugs-io/integrations/byebugs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/byebugs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/byebugs-io/vendors/byebugs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/byebugs-io-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byebugs.io/
- group: auth
  href: https://artifacts.apis.io/byebugs-io/authentication/byebugs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/byebugs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/byebugs-io/security/byebugs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byebugs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byebugs.io/
- group: other
  title: ''
  type: Features
  url: https://byebugs.io/features
- group: company
  title: ''
  type: Blog
  url: https://byebugs.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://byebugs.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byebugs.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byebugs.io/legal/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://byebugs.io/legal/dpa
- group: other
  title: ''
  type: Imprint
  url: https://byebugs.io/legal/imprint
created: '2026-12-24'
description: ByeBugs is an error tracking service hosted in France that works as a drop-in replacement for Sentry, accepting events from the Sentry SDKs developers already use. Errors are grouped into issues with search, filters, alerting and team workflows, and an AI agent explains the likely cause of each error and suggests a fix. ByeBugs also offers an MCP server so coding agents such as Claude Code, Cursor and VS Code can list issues, read stack traces, and comment on or resolve them. ByeBugs is a product of S.A.S.U PDFShift, a French company based in Paris.
image: https://cdn.byebugs.io/og-image.png
json_schemas:
- name: DeliveryMethod
  property_count: 8
  slug: byebugs-io-delivery-method
- name: Event
  property_count: 16
  slug: byebugs-io-event
- name: IssueActivity
  property_count: 9
  slug: byebugs-io-issue-activity
- name: Issue
  property_count: 25
  slug: byebugs-io-issue
- name: Organization
  property_count: 25
  slug: byebugs-io-organization
- name: Project
  property_count: 16
  slug: byebugs-io-project
jsonld:
- class_count: 12
  name: Byebugs Io Context
  property_count: 92
  slug: byebugs-io-context
layout: provider
mcp_servers:
- description: ByeBugs runs a hosted MCP server, over HTTP, so coding agents (Claude Code, Cursor, VS Code, OpenCode and any MCP-over-HTTP client that can send an API key in a header) can find issues, read stack tra
  name: ByeBugs MCP Server
  slug: byebugs-mcp-server
modified: '2026-12-24'
name: ByeBugs
nav: Providers
network: true
overview: 'ByeBugs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Issues API, Members API, Organization API, and 2 more. Tagged areas include Company, Error Tracking, Monitoring, Observability, and Sentry Compatible.


  The ByeBugs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ByeBugs'' developer surface includes documentation, authentication, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: ByeBugs Plans Pricing
  plan_count: 5
  slug: byebugs-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: ByeBugs Rate Limits
  slug: byebugs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ByeBugs API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 3
  slug: byebugs-io-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ByeBugs Authentication
  slug: byebugs-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ByeBugs Domain Security
  slug: byebugs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: archive-or-reprioritize-issues
  slug: byebugs-io-archive-or-reprioritize-issues
  url: https://artifacts.apis.io/byebugs-io/skills/byebugs-io-archive-or-reprioritize-issues.md
- name: merge-duplicate-issues
  slug: byebugs-io-merge-duplicate-issues
  url: https://artifacts.apis.io/byebugs-io/skills/byebugs-io-merge-duplicate-issues.md
- name: set-up-project-alerting
  slug: byebugs-io-set-up-project-alerting
  url: https://artifacts.apis.io/byebugs-io/skills/byebugs-io-set-up-project-alerting.md
- name: track-a-release
  slug: byebugs-io-track-a-release
  url: https://artifacts.apis.io/byebugs-io/skills/byebugs-io-track-a-release.md
- name: triage-production-error
  slug: byebugs-io-triage-production-error
  url: https://artifacts.apis.io/byebugs-io/skills/byebugs-io-triage-production-error.md
slug: byebugs-io
tags:
- Company
- Error Tracking
- Monitoring
- Observability
- Sentry Compatible
- Debugging
- MCP
- AI Agents
website: https://byebugs.io/
---
