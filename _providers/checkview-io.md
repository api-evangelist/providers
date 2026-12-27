---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 2
  name: CheckView Agentic Access
  operation_count: 140
  slug: checkview-io-agentic-access
  summary_line: 140 operations · 63 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Official Model Context Protocol server for managing CheckView tests from AI assistants: create form and WooCommerce checkout test flows, trigger runs, read results and AI failure summaries, manage web'
  name: CheckView MCP Server
  slug: checkview-mcp-server
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The admin API from CheckView, for admin.
  name: CheckView Admin API
  slug: checkview-io-admin-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The app API from CheckView, for app.
  name: CheckView App API
  slug: checkview-io-app-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The health API from CheckView, for health.
  name: CheckView Health API
  slug: checkview-io-health-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The notifications API from CheckView, for notifications.
  name: CheckView Notifications API
  slug: checkview-io-notifications-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The organizations API from CheckView, for organizations.
  name: CheckView Organizations API
  slug: checkview-io-organizations-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The personal-access-tokens API from CheckView, for personal-access-tokens.
  name: CheckView Personal Access Tokens API
  slug: checkview-io-personal-access-tokens-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The Reference Data API from CheckView, for reference data.
  name: CheckView Reference Data API
  slug: checkview-io-reference-data-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The settings API from CheckView, for settings.
  name: CheckView Settings API
  slug: checkview-io-settings-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The team API from CheckView, for team.
  name: CheckView Team API
  slug: checkview-io-team-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The test-flow-types API from CheckView, for test-flow-types.
  name: CheckView Test Flow Types API
  slug: checkview-io-test-flow-types-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The test-flows API from CheckView, for test-flows.
  name: CheckView Test Flows API
  slug: checkview-io-test-flows-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The test-runs API from CheckView, for test-runs.
  name: CheckView Test Runs API
  slug: checkview-io-test-runs-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The users API from CheckView, for users.
  name: CheckView Users API
  slug: checkview-io-users-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The ux-audits API from CheckView, for ux-audits.
  name: CheckView UX Audits API
  slug: checkview-io-ux-audits-api
- baseURL: https://api.checkview.io
  baseurl_source: declared
  description: The websites API from CheckView, for websites.
  name: CheckView Websites API
  slug: checkview-io-websites-api
artifact_total: 36
asyncapis:
- description: ''
  name: Checkview Io Webhooks
  slug: checkview-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/checkview-io/agentic-access/checkview-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkview-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/checkview-io/rate-limits/checkview-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkview-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkview-io/plans/checkview-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkview-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/rules/checkview-io-rules.yml
  title: ''
  type: Spectral
  url: rules/checkview-io-rules.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/json-ld/checkview-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkview-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkview-io/vocabulary/checkview-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkview-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/checkview-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/asyncapi/checkview-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/checkview-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/data-model/checkview-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkview-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/checkview-io/changelog/checkview-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/checkview-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/conventions/checkview-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/checkview-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/conventions/checkview-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkview-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/checkview-io/authentication/checkview-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkview-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checkview-io/scopes/checkview-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/checkview-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/lifecycle/checkview-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkview-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/errors/checkview-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkview-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkview-io/conformance/checkview-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkview-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/checkview-io/overlays/checkview-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkview-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/checkview-io/llms/checkview-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkview-io-llms.txt
- group: build
  href: https://artifacts.apis.io/checkview-io/mcp/checkview-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/checkview-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/checkview-io/mcp/checkview-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkview-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/checkview-io/well-known/checkview-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkview-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkview-io/hosts/checkview-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/checkview-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkview-io/integrations/checkview-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/checkview-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/checkview-io/vendors/checkview-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/checkview-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/checkview-io/packages/checkview-io-packages.yml
  title: ''
  type: SDKs
  url: packages/checkview-io-packages.yml
- group: build
  href: https://artifacts.apis.io/checkview-io/packages/checkview-io-packages.yml
  title: ''
  type: Packages
  url: packages/checkview-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/checkview-io/security/checkview-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkview-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkview.io/
- group: docs
  title: ''
  type: Documentation
  url: https://checkview.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.checkview.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://checkview.io/docs/rest-api-getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://checkview.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://checkview.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://checkview.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.checkview.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.checkview.io/auth/sign-up
- group: operate
  title: ''
  type: Support
  url: https://checkview.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkview.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkview.io/privacy-policy/
created: '2026-12-24'
description: CheckView is a no-code automated browser testing platform from CheckView Inc. (built in Atlanta, Georgia by the WordPress and WooCommerce agency Inspry) that continuously tests WordPress forms and WooCommerce checkout flows in a real browser, verifies notification emails arrive, records screenshots and video, and alerts teams by email, Slack or webhook. Developers drive it through a REST API authenticated with Personal Access Tokens, a provider-hosted OpenAPI document, and an official MCP server offered both as a hosted OAuth endpoint and as an npm stdio package.
image: https://checkview.io/wp-content/uploads/Content.png
json_schemas:
- name: OrganizationDto
  property_count: 27
  slug: checkview-io-organization-dto
- name: TestFlowDto
  property_count: 28
  slug: checkview-io-test-flow-dto
- name: TestFlowWithDetailsDto
  property_count: 39
  slug: checkview-io-test-flow-with-details-dto
- name: UpdateTestFlowDto
  property_count: 17
  slug: checkview-io-update-test-flow-dto
- name: WebsiteDto
  property_count: 16
  slug: checkview-io-website-dto
- name: WebsiteWithStatsDto
  property_count: 25
  slug: checkview-io-website-with-stats-dto
jsonld:
- class_count: 120
  name: Checkview Io Context
  property_count: 303
  slug: checkview-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.checkview.io requiring OAuth; 66 tools listed.
  name: CheckView MCP Server
  slug: checkview-mcp-server
modified: '2026-12-24'
name: CheckView
nav: Providers
network: true
overview: 'CheckView publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Admin API, App API, Health API, and 13 more. Tagged areas include Company, Testing, Browser Testing, WordPress, and WooCommerce.


  The CheckView catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CheckView''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: CheckView Plans Pricing
  plan_count: 3
  slug: checkview-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: CheckView Rate Limits
  slug: checkview-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: CheckView API Rules
  rule_count: 72
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 12
  slug: checkview-io-rules
scopes:
- name: CheckView Scopes
  scope_count: 9
  slug: checkview-io-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.62
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CheckView Authentication
  slug: checkview-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CheckView Domain Security
  slug: checkview-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: create-a-form-test-flow
  slug: checkview-io-create-a-form-test-flow
  url: https://artifacts.apis.io/checkview-io/skills/checkview-io-create-a-form-test-flow.md
- name: run-a-test-and-read-results
  slug: checkview-io-run-a-test-and-read-results
  url: https://artifacts.apis.io/checkview-io/skills/checkview-io-run-a-test-and-read-results.md
- name: run-a-ux-audit
  slug: checkview-io-run-a-ux-audit
  url: https://artifacts.apis.io/checkview-io/skills/checkview-io-run-a-ux-audit.md
- name: troubleshoot-a-failing-test
  slug: checkview-io-troubleshoot-a-failing-test
  url: https://artifacts.apis.io/checkview-io/skills/checkview-io-troubleshoot-a-failing-test.md
slug: checkview-io
tags:
- Company
- Testing
- Browser Testing
- WordPress
- WooCommerce
- Monitoring
- Quality Assurance
- MCP
website: https://checkview.io/
---
