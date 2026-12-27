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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: ConfigDirector Agentic Access
  operation_count: 56
  slug: configdirector-com-agentic-access
  summary_line: 56 operations · 28 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The API tokens API from ConfigDirector — 1 operation(s) for api tokens.
  name: ConfigDirector API tokens API
  slug: configdirector-com-api-tokens-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Configs API from ConfigDirector — 11 operation(s) for configs.
  name: ConfigDirector Configs API
  slug: configdirector-com-configs-api
- baseURL: https://docs.configdirector.com
  baseurl_source: declared
  description: Machine-readable indexes and agent metadata.
  name: ConfigDirector Discovery API
  slug: configdirector-com-discovery-api
- baseURL: https://docs.configdirector.com
  baseurl_source: declared
  description: Pages as Markdown.
  name: ConfigDirector Documentation API
  slug: configdirector-com-documentation-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Environments API from ConfigDirector — 2 operation(s) for environments.
  name: ConfigDirector Environments API
  slug: configdirector-com-environments-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Projects API from ConfigDirector — 2 operation(s) for projects.
  name: ConfigDirector Projects API
  slug: configdirector-com-projects-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Scanned repositories API from ConfigDirector — 2 operation(s) for scanned repositories.
  name: ConfigDirector Scanned repositories API
  slug: configdirector-com-scanned-repositories-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Segments API from ConfigDirector — 2 operation(s) for segments.
  name: ConfigDirector Segments API
  slug: configdirector-com-segments-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Tags API from ConfigDirector — 3 operation(s) for tags.
  name: ConfigDirector Tags API
  slug: configdirector-com-tags-api
- baseURL: https://api.configdirector.com/v1
  baseurl_source: declared
  description: The Webhooks API from ConfigDirector — 6 operation(s) for webhooks.
  name: ConfigDirector Webhooks API
  slug: configdirector-com-webhooks-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/configdirector-com/capabilities/configdirector-com-capability-edges.yml
  title: ConfigDirector Business Capability Map
  type: CapabilityMap
  url: capabilities/configdirector-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/configdirector-com/agentic-access/configdirector-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/configdirector-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/configdirector-com/rate-limits/configdirector-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/configdirector-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/configdirector-com/plans/configdirector-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/configdirector-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/rules/configdirector-com-rules.yml
  title: ''
  type: Spectral
  url: rules/configdirector-com-rules.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/vocabulary/configdirector-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/configdirector-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/configdirector-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/configdirector-com/cli/configdirector-com-cli.yml
  title: ''
  type: CLI
  url: cli/configdirector-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/configdirector-com/changelog/configdirector-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/configdirector-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/conventions/configdirector-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/configdirector-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/configdirector-com/sandbox/configdirector-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/configdirector-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/lifecycle/configdirector-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/configdirector-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/errors/configdirector-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/configdirector-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/configdirector-com/conformance/configdirector-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/configdirector-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/configdirector-com/overlays/configdirector-com-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/configdirector-com-admin-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/configdirector-com/llms/configdirector-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/configdirector-com-llms.txt
- group: build
  href: https://artifacts.apis.io/configdirector-com/mcp/configdirector-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/configdirector-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/configdirector-com/mcp/configdirector-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/configdirector-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/configdirector-com/well-known/configdirector-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/configdirector-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/configdirector-com/hosts/configdirector-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/configdirector-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/configdirector-com/integrations/configdirector-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/configdirector-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/configdirector-com/vendors/configdirector-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/configdirector-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/configdirector-com/packages/configdirector-com-packages.yml
  title: ''
  type: Packages
  url: packages/configdirector-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/configdirector-com/authentication/configdirector-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/configdirector-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/configdirector-com/security/configdirector-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/configdirector-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.configdirector.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.configdirector.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.configdirector.com/integrations/admin-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.configdirector.com/getting-started/quickstart
- group: build
  title: ''
  type: SDKs
  url: https://docs.configdirector.com/sdks/available-sdks
- group: operate
  title: ''
  type: Support
  url: https://www.configdirector.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.configdirector.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConfigDirector
- group: commercial
  title: ''
  type: Pricing
  url: https://www.configdirector.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.configdirector.com/
- group: start
  title: ''
  type: Login
  url: https://app.configdirector.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.configdirector.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.configdirector.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.configdirector.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/configdirector-com/terms/configdirector-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/configdirector-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/configdirector-com/privacy/configdirector-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/configdirector-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/configdirector-com/eligibility/configdirector-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/configdirector-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/configdirector-com/ai-preferences/configdirector-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/configdirector-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/configdirector-com/data-license/configdirector-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/configdirector-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/configdirector/agent-skills
created: '2026-11-04'
description: 'ConfigDirector is a feature flag and remote configuration service: teams decide what features reach their users in seconds, without redeploying, keeping changes gradual, reversible and within constraints they set, including when working with coding agents. It offers targeting rules, segments, gradual rollouts, JSON Schema validation, audit logs and cleanup/integrity alerts, SDKs for browser, mobile, Next.js/Nuxt and server platforms plus OpenFeature providers, an Admin API (OpenAPI 3.1) at api.configdirector.com, webhooks, a CLI, a Terraform provider, an MCP server and agent skills.'
image: https://www.configdirector.com/_og/s/o_286a9b0e9987ec1b.png
layout: provider
mcp_servers:
- description: Official hosted MCP server from ConfigDirector. Manage projects, environments, configs, targeting rules, segments and tags from AI coding tools; every update goes through the same validations as the d
  name: ConfigDirector MCP Server
  slug: configdirector-mcp-server
modified: '2026-11-04'
name: ConfigDirector
nav: Providers
network: true
overview: 'ConfigDirector publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API tokens API, Configs API, Discovery API, and 7 more. Tagged areas include Company, Feature Flags, Remote Configuration, Configuration Management, and Developer Tools.


  The ConfigDirector catalog on APIs.io includes 1 Spectral governance ruleset.


  ConfigDirector''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: ConfigDirector Plans Pricing
  plan_count: 3
  slug: configdirector-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: ConfigDirector Rate Limits
  slug: configdirector-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ConfigDirector API Rules
  rule_count: 46
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 6
  slug: configdirector-com-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.27
  coverage:
    artifact_dirs: 35
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 55.0
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ConfigDirector Authentication
  slug: configdirector-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ConfigDirector Domain Security
  slug: configdirector-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: configdirector-clean-up-flag
  slug: configdirector-clean-up-flag
- name: configdirector-connect
  slug: configdirector-connect
- name: configdirector-create-config
  slug: configdirector-create-config
- name: configdirector-flag-a-change
  slug: configdirector-flag-a-change
- name: configdirector-migrate-from-launchdarkly
  slug: configdirector-migrate-from-launchdarkly
- name: configdirector-roll-out
  slug: configdirector-roll-out
- name: configdirector-segments
  slug: configdirector-segments
- name: configdirector-setup
  slug: configdirector-setup
- name: configdirector-test-with-flags
  slug: configdirector-test-with-flags
- name: configdirector-use-configs-in-code
  slug: configdirector-use-configs-in-code
- name: configdirector-validate-in-ci
  slug: configdirector-validate-in-ci
slug: configdirector-com
tags:
- Company
- Feature Flags
- Remote Configuration
- Configuration Management
- Developer Tools
- OpenFeature
- SDK
- MCP
website: https://www.configdirector.com/
---
