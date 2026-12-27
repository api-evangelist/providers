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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 12
  name: MagicWP Agentic Access
  operation_count: 170
  slug: magicwp-io-agentic-access
  summary_line: 170 operations · 102 acting · 12 human-in-the-loop
api_count: 1
apis:
- description: A hosted remote Model Context Protocol server, run by MagicWP, that connects an AI assistant to a MagicWP workspace. Assistants sign in with MagicWP over OAuth (Full access or Read-only) or send a sco
  name: MagicWP MCP Server
  slug: magicwp-mcp
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The API tokens API from MagicWP, for api tokens.
  name: MagicWP API tokens API
  slug: magicwp-io-api-tokens-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Backups API from MagicWP, for backups.
  name: MagicWP Backups API
  slug: magicwp-io-backups-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Cloudflare API from MagicWP, for cloudflare.
  name: MagicWP Cloudflare API
  slug: magicwp-io-cloudflare-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Coupons API from MagicWP, for coupons.
  name: MagicWP Coupons API
  slug: magicwp-io-coupons-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Domains API from MagicWP, for domains.
  name: MagicWP Domains API
  slug: magicwp-io-domains-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Email Settings API from MagicWP, for email settings.
  name: MagicWP Email Settings API
  slug: magicwp-io-email-settings-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Invoices API from MagicWP, for invoices.
  name: MagicWP Invoices API
  slug: magicwp-io-invoices-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Plans & Addons API from MagicWP, for plans & addons.
  name: MagicWP Plans & Addons API
  slug: magicwp-io-plans-addons-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Redirects API from MagicWP, for redirects.
  name: MagicWP Redirects API
  slug: magicwp-io-redirects-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Site Config API from MagicWP, for site config.
  name: MagicWP Site Config API
  slug: magicwp-io-site-config-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Site Metrics API from MagicWP, for site metrics.
  name: MagicWP Site Metrics API
  slug: magicwp-io-site-metrics-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Sites API from MagicWP, for sites.
  name: MagicWP Sites API
  slug: magicwp-io-sites-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Snapshots API from MagicWP, for snapshots.
  name: MagicWP Snapshots API
  slug: magicwp-io-snapshots-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Subscriptions API from MagicWP, for subscriptions.
  name: MagicWP Subscriptions API
  slug: magicwp-io-subscriptions-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Tasks API from MagicWP, for tasks.
  name: MagicWP Tasks API
  slug: magicwp-io-tasks-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Templates API from MagicWP, for templates.
  name: MagicWP Templates API
  slug: magicwp-io-templates-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Tickets API from MagicWP, for tickets.
  name: MagicWP Tickets API
  slug: magicwp-io-tickets-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Updates API from MagicWP, for updates.
  name: MagicWP Updates API
  slug: magicwp-io-updates-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The WordPress API from MagicWP, for wordpress.
  name: MagicWP Word Press API
  slug: magicwp-io-wordpress-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Workspace API from MagicWP, for workspace.
  name: MagicWP Workspace API
  slug: magicwp-io-workspace-api
- baseURL: https://api.magicwp.io
  baseurl_source: declared
  description: The Workspaces API from MagicWP, for workspaces.
  name: MagicWP Workspaces API
  slug: magicwp-io-workspaces-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/magicwp-io/agentic-access/magicwp-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magicwp-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/magicwp-io/rate-limits/magicwp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magicwp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magicwp-io/plans/magicwp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicwp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/rules/magicwp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/magicwp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/json-ld/magicwp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magicwp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/magicwp-io/vocabulary/magicwp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magicwp-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/magicwp-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/data-model/magicwp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magicwp-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/magicwp-io/changelog/magicwp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/magicwp-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/conventions/magicwp-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/magicwp-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/conventions/magicwp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magicwp-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/magicwp-io/security/magicwp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magicwp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magicwp-io/scopes/magicwp-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/magicwp-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/lifecycle/magicwp-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/magicwp-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/errors/magicwp-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/magicwp-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/errors/magicwp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magicwp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magicwp-io/conformance/magicwp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magicwp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magicwp-io/llms/magicwp-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicwp-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/magicwp-io/llms/magicwp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicwp-io-llms.txt
- group: build
  href: https://artifacts.apis.io/magicwp-io/mcp/magicwp-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/magicwp-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/magicwp-io/mcp/magicwp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magicwp-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/magicwp-io/well-known/magicwp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicwp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicwp-io/hosts/magicwp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magicwp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/magicwp-io/integrations/magicwp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/magicwp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/magicwp-io/vendors/magicwp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/magicwp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/magicwp-io/packages/magicwp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/magicwp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/magicwp-io/packages/magicwp-io-packages.yml
  title: ''
  type: Packages
  url: packages/magicwp-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://magicwp.io/features/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.magicwp.io
- group: auth
  href: https://artifacts.apis.io/magicwp-io/authentication/magicwp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magicwp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/magicwp-io/security/magicwp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicwp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magicwp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magicwp.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magicwp.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magicwp.io/account/api-tokens
- group: operate
  title: ''
  type: Support
  url: https://magicwp.io/help
- group: company
  title: ''
  type: Blog
  url: https://magicwp.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magicwpio
- group: commercial
  title: ''
  type: Pricing
  url: https://magicwp.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.magicwp.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magicwp.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magicwp.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://magicwp.io/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://magicwp.io/privacy
created: '2026-12-25'
description: MagicWP (MagicWP, Inc.) is a managed WordPress cloud hosting platform for personal sites, WooCommerce stores, agencies and high-traffic websites, with staging, daily backups, a managed WAF, edge caching and one-click migrations. It publishes a public REST API at api.magicwp.io, described by a self-hosted OpenAPI 3.1 document, for managing sites, backups, domains, redirects, PHP, caching, plugins, themes, WordPress users and updates with workspace-scoped bearer tokens, and runs a hosted remote MCP server at mcp.magicwp.io that lets AI assistants such as Claude, ChatGPT, Cursor, Codex and Gemini CLI operate the same hosting over OAuth or an API token.
image: https://magicwp.io/social-image.png
json_schemas:
- name: DemoCreate
  property_count: 6
  slug: magicwp-io-demo-create
- name: PlanRead
  property_count: 21
  slug: magicwp-io-plan-read
- name: SiteCreate
  property_count: 15
  slug: magicwp-io-site-create
- name: SiteRead
  property_count: 45
  slug: magicwp-io-site-read
- name: SubscriptionRead
  property_count: 33
  slug: magicwp-io-subscription-read
- name: WpDirectoryItem
  property_count: 15
  slug: magicwp-io-wp-directory-item
jsonld:
- class_count: 120
  name: Magicwp Io Context
  property_count: 270
  slug: magicwp-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.magicwp.io over streamable HTTP requiring OAuth; 60 tools listed.
  name: MagicWP MCP Server
  slug: magicwp-mcp-server
modified: '2026-12-25'
name: MagicWP
nav: Providers
network: true
overview: 'MagicWP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including API tokens API, Backups API, Cloudflare API, and 19 more. Tagged areas include Company, WordPress, Hosting, Managed Hosting, and WooCommerce.


  The MagicWP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MagicWP''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
plans:
- name: MagicWP Plans Pricing
  plan_count: 4
  slug: magicwp-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: MagicWP Rate Limits
  slug: magicwp-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MagicWP API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 10
  slug: magicwp-io-rules
scopes:
- name: MagicWP Scopes
  scope_count: 3
  slug: magicwp-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 71.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: first-party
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
    score: 22.2
security:
- kind: authentication
  name: MagicWP Authentication
  slug: magicwp-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: MagicWP Domain Security
  slug: magicwp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MagicWP Vulnerability Disclosure
  slug: magicwp-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: create-site
  slug: magicwp-io-create-site
  url: https://artifacts.apis.io/magicwp-io/skills/magicwp-io-create-site.md
- name: destructive-actions
  slug: magicwp-io-destructive-actions
  url: https://artifacts.apis.io/magicwp-io/skills/magicwp-io-destructive-actions.md
- name: health-report
  slug: magicwp-io-health-report
  url: https://artifacts.apis.io/magicwp-io/skills/magicwp-io-health-report.md
slug: magicwp-io
tags:
- Company
- WordPress
- Hosting
- Managed Hosting
- WooCommerce
- MCP
- Cloud Hosting
- Backups
- Staging
website: https://magicwp.io/
---
