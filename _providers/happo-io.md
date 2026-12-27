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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Happo Agentic Access
  operation_count: 27
  slug: happo-io-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- description: A remote MCP server (Streamable HTTP, OAuth 2.1) that lets AI assistants list comparisons for a commit, inspect diffs, accept or reject comparisons and diffs, report flake, and read render logs.
  name: Happo MCP Server
  slug: happo-mcp-server
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Billing API from Happo, for billing.
  name: Happo Billing API
  slug: happo-io-billing-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Comparisons API from Happo, for comparisons.
  name: Happo Comparisons API
  slug: happo-io-comparisons-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Components API from Happo, for components.
  name: Happo Components API
  slug: happo-io-components-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Diff Counts API from Happo, for diff counts.
  name: Happo Diff Counts API
  slug: happo-io-diff-counts-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Flake API from Happo, for flake.
  name: Happo Flake API
  slug: happo-io-flake-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Ignored Diffs API from Happo, for ignored diffs.
  name: Happo Ignored Diffs API
  slug: happo-io-ignored-diffs-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Jobs API from Happo, for jobs.
  name: Happo Jobs API
  slug: happo-io-jobs-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Projects API from Happo, for projects.
  name: Happo Projects API
  slug: happo-io-projects-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Reports API from Happo, for reports.
  name: Happo Reports API
  slug: happo-io-reports-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Skip API from Happo, for skip.
  name: Happo Skip API
  slug: happo-io-skip-api
- baseURL: https://happo.io
  baseurl_source: declared
  description: The Subscriptions API from Happo, for subscriptions.
  name: Happo Subscriptions API
  slug: happo-io-subscriptions-api
artifact_total: 32
asyncapis:
- description: ''
  name: Happo Io Webhooks
  slug: happo-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/happo-io/agentic-access/happo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/happo-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/happo-io/plans/happo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/happo-io/rules/happo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/happo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/happo-io/json-ld/happo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/happo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/happo-io/vocabulary/happo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/happo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/happo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/happo-io/asyncapi/happo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/happo-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/happo-io/data-model/happo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/happo-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/happo-io/cli/happo-io-cli.yml
  title: ''
  type: CLI
  url: cli/happo-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/happo-io/changelog/happo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/happo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/happo-io/conventions/happo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happo-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://happo.io/security
- group: auth
  href: https://artifacts.apis.io/happo-io/scopes/happo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/happo-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.happo.io/docs/migrating-from-legacy-packages
- group: design
  href: https://artifacts.apis.io/happo-io/lifecycle/happo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/happo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/happo-io/errors/happo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/happo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/happo-io/conformance/happo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happo-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/happo-io/overlays/happo-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/happo-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/happo-io/llms/happo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happo-io-llms.txt
- group: build
  href: https://artifacts.apis.io/happo-io/mcp/happo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/happo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/happo-io/mcp/happo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/happo-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/happo-io/well-known/happo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/happo-io-security.txt
- group: agent
  href: https://artifacts.apis.io/happo-io/well-known/happo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/happo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/happo-io/hosts/happo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/happo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/happo-io/integrations/happo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/happo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/happo-io/vendors/happo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/happo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/happo-io/packages/happo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/happo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/happo-io/packages/happo-io-packages.yml
  title: ''
  type: Packages
  url: packages/happo-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://happo.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/happo-io/authentication/happo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/happo-io/security/happo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/happo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/happo-io/security/happo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://happo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.happo.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.happo.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://happo.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://happo.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://happo.io/release-notes/happo-package
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happo
- group: commercial
  title: ''
  type: Pricing
  url: https://happo.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://happo.io/signup
- group: start
  title: ''
  type: Login
  url: https://happo.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://happo.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://happo.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://happo.io/security
created: '2026-12-25'
description: Happo is a visual and accessibility regression testing service from Happo LLC. It renders UI from Storybook stories, Playwright, Cypress, Vitest, WebdriverIO or Selenium tests in Chrome, Firefox, Edge and Safari, shows what each pull request changed, and checks accessibility in the same run. A JSON API at happo.io (Basic or JWT auth) creates and compares reports, resolves comparisons, manages flakes and jobs, and an OAuth-protected remote MCP server lets AI assistants review visual diffs.
image: https://happo.io/og/site.png
json_schemas:
- name: BlockApproval
  property_count: 6
  slug: happo-io-block-approval
- name: Comparison
  property_count: 13
  slug: happo-io-comparison
- name: ComparisonStatus
  property_count: 13
  slug: happo-io-comparison-status
- name: DeepCompareSettings
  property_count: 5
  slug: happo-io-deep-compare-settings
- name: Flake
  property_count: 10
  slug: happo-io-flake
- name: JobDetails
  property_count: 11
  slug: happo-io-job-details
jsonld:
- class_count: 16
  name: Happo Io Context
  property_count: 66
  slug: happo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at happo.io requiring OAuth; 12 tools listed.
  name: Happo MCP server
  slug: happo-mcp-server
modified: '2026-12-25'
name: Happo
nav: Providers
network: true
overview: 'Happo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Billing API, Comparisons API, Components API, and 9 more. Tagged areas include Company, Visual Regression Testing, Accessibility Testing, Testing, and Screenshots.


  The Happo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Happo''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 38 more developer resources.'
plans:
- name: Happo Plans Pricing
  plan_count: 4
  slug: happo-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Happo Rate Limits
  slug: happo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Happo API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: happo-io-rules
scopes:
- name: Happo Scopes
  scope_count: 1
  slug: happo-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.56
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Happo Authentication
  slug: happo-io-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Happo Domain Security
  slug: happo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Happo Vulnerability Disclosure
  slug: happo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: happo-io-check-usage
  slug: happo-io-check-usage
  url: https://artifacts.apis.io/happo-io/skills/happo-io-check-usage.md
- name: happo-io-review-visual-comparison
  slug: happo-io-review-visual-comparison
  url: https://artifacts.apis.io/happo-io/skills/happo-io-review-visual-comparison.md
- name: happo-io-triage-flakes
  slug: happo-io-triage-flakes
  url: https://artifacts.apis.io/happo-io/skills/happo-io-triage-flakes.md
slug: happo-io
tags:
- Company
- Visual Regression Testing
- Accessibility Testing
- Testing
- Screenshots
- Continuous Integration
- MCP
- Developer Tools
website: https://happo.io/
---
