---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.form.io
  baseurl_source: declared
  description: The Form.io REST API, documented by Form.io as a Postman collection at apidocs.form.io. It covers platform administration (projects, teams, stages and tags), project configuration (forms, actions, rol
  name: Form.io API
  slug: form-io-api
artifact_total: 22
collections:
- collection_type: postman
  name: Form.io API Documentation
  slug: postman-form-io-api
common:
- group: operate
  href: https://artifacts.apis.io/form-io/rate-limits/form-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/form-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/form-io/plans/form-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/form-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/form-io/rules/form-io-rules.yml
  title: ''
  type: Spectral
  url: rules/form-io-rules.yml
- group: design
  href: https://artifacts.apis.io/form-io/vocabulary/form-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/form-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/form-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/form-io/components/form-io-components.yml
  title: ''
  type: Components
  url: components/form-io-components.yml
- group: build
  href: https://artifacts.apis.io/form-io/cli/form-io-cli.yml
  title: ''
  type: CLI
  url: cli/form-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/form-io/changelog/form-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/form-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/form-io/conventions/form-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/form-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/form-io/authentication/form-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/form-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.form.io/
- group: design
  href: https://artifacts.apis.io/form-io/lifecycle/form-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/form-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/form-io/errors/form-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/form-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/form-io/conformance/form-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/form-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/form-io/llms/form-io-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/form-io-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/form-io/llms/form-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/form-io-llms.txt
- group: build
  href: https://artifacts.apis.io/form-io/mcp/form-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/form-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/form-io/mcp/form-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/form-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/form-io/well-known/form-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/form-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/form-io/hosts/form-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/form-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/form-io/integrations/form-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/form-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/form-io/vendors/form-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/form-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/form-io/packages/form-io-packages.yml
  title: ''
  type: SDKs
  url: packages/form-io-packages.yml
- group: build
  href: https://artifacts.apis.io/form-io/packages/form-io-packages.yml
  title: ''
  type: Packages
  url: packages/form-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/form-io/security/form-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/form-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://form.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.form.io/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.form.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.form.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.form.io/working-with-support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.form.io/
- group: start
  title: ''
  type: Login
  url: https://portal.form.io/
- group: company
  title: ''
  type: Blog
  url: https://form.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://form.io/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://form.io/release-notes/
- group: commercial
  title: ''
  type: Pricing
  url: https://form.io/configuration-based-pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://form.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://form.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formio
- group: build
  title: ''
  type: Postman
  url: https://apidocs.form.io/
- group: operate
  title: ''
  type: ContactUs
  url: https://form.io/contact-us/
- group: company
  title: ''
  type: Partners
  url: https://form.io/formio-partners/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.form.io/graphql
  - status: 401
    url: https://api.form.io/mcp
  - status: 200
    url: https://form.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Form.io is a self-hosted, API-first form and data management platform for regulated industries. Every form built in its drag-and-drop builder automatically becomes a REST API for submission data, and the platform exposes Platform-scope APIs (projects, teams, stages), Project-scope APIs (forms, actions, roles, access) and Runtime-scope APIs (submissions, authentication) plus a PDF server API. Form.io also ships the open-source formio.js renderer and SDK, Angular and React integration libraries, a CLI, an MCP server (@formio/mcp) with an agent skills library, and the Universal Agent Gateway for AI agent governance.
image: https://form.io/wp-content/uploads/thumbnail-formio-home-developer-productivity-platform.webp
layout: provider
mcp_servers:
- description: Form.io publishes an official MCP server, @formio/mcp, that exposes Form.io Enterprise Server operations (forms, form revisions, roles, actions and project templates/tags) as MCP tools for coding agen
  name: Form.io MCP Server
  slug: form-io-mcp-server
modified: '2026-12-24'
name: Form.io
nav: Providers
network: true
overview: 'Form.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Forms, Form Builder, Low-Code, and Data Management.


  The Form.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Form.io''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: Form.io Plans Pricing
  plan_count: 13
  slug: form-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Form.io Rate Limits
  slug: form-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Form.io API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: form-io-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 50.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.21
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 11.4
    developer_ergonomics: 83.7
    discoverability: 73.3
    operational_transparency: 52.4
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Form.io Authentication
  slug: form-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Form.io Domain Security
  slug: form-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 14
skills:
- name: formio-actions
  slug: form-io-formio-actions
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-actions.md
- name: formio-angular
  slug: form-io-formio-angular
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-angular.md
- name: formio-api
  slug: form-io-formio-api
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-api.md
- name: formio-application
  slug: form-io-formio-application
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-application.md
- name: formio-auth
  slug: form-io-formio-auth
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-auth.md
- name: formio-extensions
  slug: form-io-formio-extensions
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-extensions.md
- name: formio-form-builder
  slug: form-io-formio-form-builder
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-form-builder.md
- name: formio-form
  slug: form-io-formio-form
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-form.md
- name: formio-mcp-setup
  slug: form-io-formio-mcp-setup
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-mcp-setup.md
- name: formio-react
  slug: form-io-formio-react
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-react.md
- name: formio-resource-planner
  slug: form-io-formio-resource-planner
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-resource-planner.md
- name: formio-schema
  slug: form-io-formio-schema
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-schema.md
- name: formio-sdk
  slug: form-io-formio-sdk
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-sdk.md
- name: formio-uag
  slug: form-io-formio-uag
  url: https://artifacts.apis.io/form-io/skills/form-io-formio-uag.md
slug: form-io
tags:
- Company
- Forms
- Form Builder
- Low-Code
- Data Management
- PDF
- Self-Hosted
- MCP
- Regulated Industries
website: https://form.io/
---
