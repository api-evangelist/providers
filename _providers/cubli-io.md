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
  - sandbox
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
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 358
  human_in_the_loop: 32
  name: Cubli Agentic Access
  operation_count: 540
  slug: cubli-io-agentic-access
  summary_line: 540 operations · 358 acting · 32 human-in-the-loop
api_count: 2
apis:
- description: 'Cubli''s MCP surface for AI tools: a hosted connector at https://mcp.cubli.io (streamable HTTP, OAuth sign-in, used by Claude, ChatGPT and coding tools) and a local stdio server in the Cubli CLI (npx -'
  name: Cubli MCP
  slug: cubli-mcp
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Abuse API from Cubli, for abuse.
  name: Cubli Abuse API
  slug: cubli-io-abuse-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Account API from Cubli, for account.
  name: Cubli Account API
  slug: cubli-io-account-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Auth API from Cubli, for auth.
  name: Cubli Auth API
  slug: cubli-io-auth-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Billing API from Cubli, for billing.
  name: Cubli Billing API
  slug: cubli-io-billing-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Blueprints API from Cubli, for blueprints.
  name: Cubli Blueprints API
  slug: cubli-io-blueprints-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The CLI login API from Cubli, for cli login.
  name: Cubli CLI login API
  slug: cubli-io-cli-login-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Connections API from Cubli, for connections.
  name: Cubli Connections API
  slug: cubli-io-connections-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Data API from Cubli, for data.
  name: Cubli Data API
  slug: cubli-io-data-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Databases API from Cubli, for databases.
  name: Cubli Databases API
  slug: cubli-io-databases-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Deployments API from Cubli, for deployments.
  name: Cubli Deployments API
  slug: cubli-io-deployments-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Domains API from Cubli, for domains.
  name: Cubli Domains API
  slug: cubli-io-domains-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Environments API from Cubli, for environments.
  name: Cubli Environments API
  slug: cubli-io-environments-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Git hosts API from Cubli, for git hosts.
  name: Cubli Git hosts API
  slug: cubli-io-git-hosts-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The GitHub API from Cubli, for github.
  name: Cubli GitHub API
  slug: cubli-io-github-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Hosting moves API from Cubli, for hosting moves.
  name: Cubli Hosting moves API
  slug: cubli-io-hosting-moves-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Magento API from Cubli, for magento.
  name: Cubli Magento API
  slug: cubli-io-magento-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Mail API from Cubli, for mail.
  name: Cubli Mail API
  slug: cubli-io-mail-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Mail hosting API from Cubli, for mail hosting.
  name: Cubli Mail hosting API
  slug: cubli-io-mail-hosting-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Mailboxes API from Cubli, for mailboxes.
  name: Cubli Mailboxes API
  slug: cubli-io-mailboxes-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Members API from Cubli, for members.
  name: Cubli Members API
  slug: cubli-io-members-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Migrations API from Cubli, for migrations.
  name: Cubli Migrations API
  slug: cubli-io-migrations-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Notifications API from Cubli, for notifications.
  name: Cubli Notifications API
  slug: cubli-io-notifications-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Orders API from Cubli, for orders.
  name: Cubli Orders API
  slug: cubli-io-orders-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Partners API from Cubli, for partners.
  name: Cubli Partners API
  slug: cubli-io-partners-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Projects API from Cubli, for projects.
  name: Cubli Projects API
  slug: cubli-io-projects-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Public API from Cubli, for public.
  name: Cubli Public API
  slug: cubli-io-public-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Redirects API from Cubli, for redirects.
  name: Cubli Redirects API
  slug: cubli-io-redirects-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Registered domains API from Cubli, for registered domains.
  name: Cubli Registered domains API
  slug: cubli-io-registered-domains-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Services API from Cubli, for services.
  name: Cubli Services API
  slug: cubli-io-services-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Shopware API from Cubli, for shopware.
  name: Cubli Shopware API
  slug: cubli-io-shopware-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Status API from Cubli, for status.
  name: Cubli Status API
  slug: cubli-io-status-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Support API from Cubli, for support.
  name: Cubli Support API
  slug: cubli-io-support-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Templates API from Cubli, for templates.
  name: Cubli Templates API
  slug: cubli-io-templates-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Variables API from Cubli, for variables.
  name: Cubli Variables API
  slug: cubli-io-variables-api
- baseURL: https://api.cubli.io
  baseurl_source: declared
  description: The Workspaces API from Cubli, for workspaces.
  name: Cubli Workspaces API
  slug: cubli-io-workspaces-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/cubli-io/overlays/cubli-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cubli-io-openapi-overlay.yaml
- group: auth
  title: ''
  type: Security
  url: https://api.cubli.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/cubli-io/security/cubli-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cubli-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cubli-io/agentic-access/cubli-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cubli-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cubli-io/rate-limits/cubli-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cubli-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cubli-io/plans/cubli-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cubli-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/rules/cubli-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cubli-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/json-ld/cubli-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cubli-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cubli-io/vocabulary/cubli-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cubli-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cubli-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/data-model/cubli-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cubli-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cubli-io/cli/cubli-io-cli.yml
  title: ''
  type: CLI
  url: cli/cubli-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cubli-io/changelog/cubli-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cubli-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/conventions/cubli-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cubli-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/conventions/cubli-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cubli-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/cubli-io/sandbox/cubli-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cubli-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cubli-io/scopes/cubli-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cubli-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.cubli.io/v1/public/status
- group: design
  href: https://artifacts.apis.io/cubli-io/lifecycle/cubli-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cubli-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/errors/cubli-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cubli-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cubli-io/conformance/cubli-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cubli-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cubli-io/llms/cubli-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cubli-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cubli-io/mcp/cubli-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cubli-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cubli-io/mcp/cubli-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cubli-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cubli-io/well-known/cubli-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubli-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/cubli-io/well-known/cubli-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubli-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/cubli-io/well-known/cubli-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cubli-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/cubli-io/well-known/cubli-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cubli-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cubli-io/hosts/cubli-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cubli-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cubli-io/integrations/cubli-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cubli-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cubli-io/vendors/cubli-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cubli-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cubli-io/packages/cubli-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cubli-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cubli-io/packages/cubli-io-packages.yml
  title: ''
  type: Packages
  url: packages/cubli-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cubli-io/authentication/cubli-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cubli-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cubli-io/security/cubli-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubli-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cubli.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cubli.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cubli.io/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cubli.io/support/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://www.cubli.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cubli.io/pricing/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.cubli.io/roadmap/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cubli.io/changelog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubli.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubli.io/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.cubli.io/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.cubli.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cubli.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.cubli.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.cubli.io/llms.txt
created: '2026-12-24'
description: 'Cubli is a hosting platform from Cubli B.V. in the Netherlands for agencies, developers and businesses: websites, web shops and apps with Postgres/MySQL databases, managed WordPress, domains, DNS and mailboxes in one place, with servers and data in Europe. Apps deploy from GitHub on every push, from the dashboard, from the Cubli CLI (npx @cubli/cli) or from an AI tool over MCP, with staging, one-click rollback and backups that are restore-tested weekly. The Cubli API at api.cubli.io, described by a published OpenAPI document, is the same API the CLI and the hosted MCP connector at mcp.cubli.io use.'
image: https://www.cubli.io/og/cubli.png
json_schemas:
- name: AppSettingsView
  property_count: 19
  slug: cubli-io-app-settings-view
- name: HostingMove
  property_count: 22
  slug: cubli-io-hosting-move
- name: Partner
  property_count: 34
  slug: cubli-io-partner
- name: RegisteredDomain
  property_count: 30
  slug: cubli-io-registered-domain
- name: Service
  property_count: 27
  slug: cubli-io-service
- name: ServiceTemplate
  property_count: 8
  slug: cubli-io-service-template
jsonld:
- class_count: 120
  name: Cubli Io Context
  property_count: 532
  slug: cubli-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cubli.io requiring OAuth; 31 tools listed.
  name: Cubli MCP
  slug: cubli-mcp
modified: '2026-12-24'
name: Cubli
nav: Providers
network: true
overview: 'Cubli publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Abuse API, Account API, Auth API, and 33 more. Tagged areas include Company, Hosting, Web Hosting, WordPress, and Domains.


  The Cubli catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cubli''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, support, and 43 more developer resources.'
plans:
- name: Cubli Plans Pricing
  plan_count: 4
  slug: cubli-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Cubli Rate Limits
  slug: cubli-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Cubli API Rules
  rule_count: 50
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 15
  slug: cubli-io-rules
scopes:
- name: Cubli Scopes
  scope_count: 4
  slug: cubli-io-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.26
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Cubli Authentication
  slug: cubli-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Cubli Domain Security
  slug: cubli-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cubli Vulnerability Disclosure
  slug: cubli-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: cubli-io-connect-a-domain
  slug: cubli-io-connect-a-domain
  url: https://artifacts.apis.io/cubli-io/skills/cubli-io-connect-a-domain.md
- name: cubli-io-database-for-an-app
  slug: cubli-io-database-for-an-app
  url: https://artifacts.apis.io/cubli-io/skills/cubli-io-database-for-an-app.md
- name: cubli-io-deploy-and-roll-back
  slug: cubli-io-deploy-and-roll-back
  url: https://artifacts.apis.io/cubli-io/skills/cubli-io-deploy-and-roll-back.md
- name: cubli-io-staging-and-promote
  slug: cubli-io-staging-and-promote
  url: https://artifacts.apis.io/cubli-io/skills/cubli-io-staging-and-promote.md
slug: cubli-io
tags:
- Company
- Hosting
- Web Hosting
- WordPress
- Domains
- DNS
- Deployment
- Platform-as-a-Service
- MCP
- CLI
- Netherlands
- Europe
website: https://cubli.io/
---
