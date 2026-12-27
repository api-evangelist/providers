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
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 3
  name: Fomr Agentic Access
  operation_count: 43
  slug: fomr-io-agentic-access
  summary_line: 43 operations · 24 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: List custom domains and attach them to forms.
  name: Fomr Domains API
  slug: fomr-io-domains-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Create, read, write, publish, and move forms through their lifecycle.
  name: Fomr Forms API
  slug: fomr-io-forms-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: The organization, member, and Personal Access Token behind a call.
  name: Fomr Identity API
  slug: fomr-io-identity-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Read and export the responses of a form.
  name: Fomr Submissions API
  slug: fomr-io-submissions-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Convert forms to and from Private Templates.
  name: Fomr Templates API
  slug: fomr-io-templates-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Read the themes a form can use and find background images.
  name: Fomr Themes API
  slug: fomr-io-themes-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Plan limits, current usage, and the live API budget.
  name: Fomr Usage API
  slug: fomr-io-usage-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: Manage the workflows of a form and list integration connections.
  name: Fomr Workflows API
  slug: fomr-io-workflows-api
- baseURL: https://platform.fomr.io
  baseurl_source: declared
  description: List, create, rename, and reorder workspaces.
  name: Fomr Workspaces API
  slug: fomr-io-workspaces-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/fomr-io/agentic-access/fomr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fomr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fomr-io/rate-limits/fomr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fomr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fomr-io/plans/fomr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fomr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/rules/fomr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fomr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/json-ld/fomr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fomr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fomr-io/vocabulary/fomr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fomr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fomr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/data-model/fomr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fomr-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/components/fomr-io-components.yml
  title: ''
  type: Components
  url: components/fomr-io-components.yml
- group: build
  href: https://artifacts.apis.io/fomr-io/cli/fomr-io-cli.yml
  title: ''
  type: CLI
  url: cli/fomr-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fomr-io/changelog/fomr-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fomr-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/conventions/fomr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fomr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/conventions/fomr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fomr-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fomr-io/sandbox/fomr-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fomr-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fomr.io/security
- group: operate
  href: https://artifacts.apis.io/fomr-io/lifecycle/fomr-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fomr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/lifecycle/fomr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fomr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/errors/fomr-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fomr-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/errors/fomr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fomr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fomr-io/conformance/fomr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fomr-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/fomr-io/overlays/fomr-io-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fomr-io-platform-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fomr-io/llms/fomr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fomr-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fomr-io/mcp/fomr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fomr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fomr-io/mcp/fomr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fomr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fomr-io/well-known/fomr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fomr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fomr-io/hosts/fomr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fomr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fomr-io/integrations/fomr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fomr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fomr-io/vendors/fomr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fomr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fomr-io/packages/fomr-io-packages.yml
  title: ''
  type: Packages
  url: packages/fomr-io-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/byzyk
- group: auth
  href: https://artifacts.apis.io/fomr-io/authentication/fomr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fomr-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fomr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fomr.io/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://fomr.io/help/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://fomr.io/help/quick-start
- group: operate
  title: ''
  type: Support
  url: https://fomr.io/help
- group: company
  title: ''
  type: Blog
  url: https://fomr.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://fomr.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://fomr.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://fomr.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fomr.io/app/create-account
- group: start
  title: ''
  type: Login
  url: https://fomr.io/app/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fomr.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fomr.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://fomr.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.fomr.io/status/all
- group: build
  title: ''
  type: SDKs
  url: https://fomr.io/help/api/sdk
- group: auth
  href: https://artifacts.apis.io/fomr-io/security/fomr-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fomr-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fomr-io/security/fomr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fomr-io-domain-security.yml
created: '2026-12-25'
description: Fomr (fomr.io) is a small, independent online form builder designed to be run by AI agents as well as by hand. Users connect Claude, ChatGPT, Gemini or another MCP client to the hosted Fomr MCP server to create, style and publish forms and read submissions, or build in the visual editor with conditional logic, scoring, themes and embeds. Fomr also offers a REST Platform API over HTTPS with JSON, an SDK and a CLI, available on Free and Pro plans with unlimited responses on every plan. Founded by Bohdan Khodakivskyi.
image: https://fomr.io/og.png
json_schemas:
- name: ModelPlatformCanonicalBlueprint
  property_count: 11
  slug: fomr-io-model-platform-canonical-blueprint
- name: ModelPlatformFormBlueprintInput
  property_count: 11
  slug: fomr-io-model-platform-form-blueprint-input
- name: ModelPlatformFormCreateResult
  property_count: 17
  slug: fomr-io-model-platform-form-create-result
- name: ModelPlatformForm
  property_count: 16
  slug: fomr-io-model-platform-form
- name: ModelPlatformWorkflow
  property_count: 9
  slug: fomr-io-model-platform-workflow
- name: ModelPlatformWorkflowWriteInput
  property_count: 9
  slug: fomr-io-model-platform-workflow-write-input
jsonld:
- class_count: 120
  name: Fomr Io Context
  property_count: 196
  slug: fomr-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.fomr.io over streamable HTTP requiring OAuth; 41 tools listed.
  name: Fomr MCP Server
  slug: io-fomr-mcp
modified: '2026-12-25'
name: Fomr
nav: Providers
network: true
overview: 'Fomr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Domains API, Forms API, Identity API, and 6 more. Tagged areas include Company, Forms, Form Builder, MCP, and AI Agents.


  The Fomr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fomr''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Fomr Plans Pricing
  plan_count: 3
  slug: fomr-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 7
  name: Fomr Rate Limits
  slug: fomr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Fomr API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 8
  slug: fomr-io-rules
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.52
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 83.3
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
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fomr Authentication
  slug: fomr-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Fomr Domain Security
  slug: fomr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Fomr Trust Center
  slug: fomr-io-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: automate-with-a-workflow
  slug: fomr-io-automate-with-a-workflow
  url: https://artifacts.apis.io/fomr-io/skills/fomr-io-automate-with-a-workflow.md
- name: build-and-publish-a-form
  slug: fomr-io-build-and-publish-a-form
  url: https://artifacts.apis.io/fomr-io/skills/fomr-io-build-and-publish-a-form.md
- name: edit-a-published-form
  slug: fomr-io-edit-a-published-form
  url: https://artifacts.apis.io/fomr-io/skills/fomr-io-edit-a-published-form.md
- name: read-form-submissions
  slug: fomr-io-read-form-submissions
  url: https://artifacts.apis.io/fomr-io/skills/fomr-io-read-form-submissions.md
slug: fomr-io
tags:
- Company
- Forms
- Form Builder
- MCP
- AI Agents
- Surveys
- No-Code
website: https://fomr.io/
---
