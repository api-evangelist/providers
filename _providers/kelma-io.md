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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 5
  name: Kelma Agentic Access
  operation_count: 110
  slug: kelma-io-agentic-access
  summary_line: 110 operations · 65 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Who the token belongs to, and your account activity.
  name: Kelma Account API
  slug: kelma-io-account-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Install WordPress on a site, and manage WordPress multisite.
  name: Kelma Applications API
  slug: kelma-io-applications-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Nightly backups (newest 14 kept) and on-demand snapshots (newest 5 kept), both of files + every database and kept up to 14 days; restores and downloads.
  name: Kelma Backups API
  slug: kelma-io-backups-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Cloudflare edge cache, Nginx FastCGI cache and PHP OPcache.
  name: Kelma Cache & performance API
  slug: kelma-io-cache-performance-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Give teammates access to one site.
  name: Kelma Collaborators API
  slug: kelma-io-collaborators-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Reveal or reset SFTP/SSH and database passwords.
  name: Kelma Credentials API
  slug: kelma-io-credentials-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Scheduled commands and built-in automations.
  name: Kelma Cron jobs API
  slug: kelma-io-cron-jobs-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: MySQL databases and their users.
  name: Kelma Databases API
  slug: kelma-io-databases-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Manage DNS in your own Cloudflare account (connect it once in Profile → Integrations).
  name: Kelma DNS API
  slug: kelma-io-dns-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Extra domains (aliases) and the primary domain of a site. SSL is issued and renewed automatically by Cloudflare for every domain.
  name: Kelma Domains API
  slug: kelma-io-domains-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Deploy a site from a GitHub repository, manually or on every push.
  name: Kelma Git API
  slug: kelma-io-git-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Server health, traffic analytics, logs and periodic email reports.
  name: Kelma Monitoring & reports API
  slug: kelma-io-monitoring-reports-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Copy files and/or database tables from one site (usually staging) onto another.
  name: Kelma Push to live API
  slug: kelma-io-push-to-live-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Server-level redirects.
  name: Kelma Redirects API
  slug: kelma-io-redirects-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Cloudflare firewall options, security headers, TLS and development mode.
  name: Kelma Security API
  slug: kelma-io-security-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Create, list and delete sites; change PHP and site settings.
  name: Kelma Sites API
  slug: kelma-io-sites-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: Run a shell or WP-CLI command on the site.
  name: Kelma Terminal API
  slug: kelma-io-terminal-api
- baseURL: https://api.kelma.io
  baseurl_source: declared
  description: 'Core, plugin and theme updates, plugins, themes, users and database search-replace. Slow jobs (updates, installs, search-replace) are queued: poll the returned task.'
  name: Kelma Word Press API
  slug: kelma-io-wordpress-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/kelma-io/agentic-access/kelma-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kelma-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kelma-io/rate-limits/kelma-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kelma-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kelma-io/plans/kelma-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kelma-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/rules/kelma-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kelma-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/json-ld/kelma-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kelma-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kelma-io/vocabulary/kelma-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kelma-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kelma-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/data-model/kelma-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kelma-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/kelma-io/cli/kelma-io-cli.yml
  title: ''
  type: CLI
  url: cli/kelma-io-cli.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/conventions/kelma-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kelma-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kelma-io/scopes/kelma-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kelma-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/kelma-io/lifecycle/kelma-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kelma-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/lifecycle/kelma-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kelma-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/errors/kelma-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kelma-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kelma-io/conformance/kelma-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kelma-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/kelma-io/overlays/kelma-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kelma-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kelma-io/llms/kelma-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kelma-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kelma-io/well-known/kelma-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kelma-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kelma-io/hosts/kelma-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kelma-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kelma-io/integrations/kelma-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kelma-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kelma-io/vendors/kelma-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kelma-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kelma-io/authentication/kelma-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kelma-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kelma-io/security/kelma-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kelma-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kelma.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kelma.io/knowledge-base/
- group: docs
  title: ''
  type: APIReference
  url: https://api.kelma.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://kelma.io/knowledge-base/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://support.kelma.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kelma.io/
- group: company
  title: ''
  type: Blog
  url: https://kelma.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kelma-io
- group: commercial
  title: ''
  type: Pricing
  url: https://kelma.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://dash.kelma.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kelma.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kelma.io/privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kelma.io/llms.txt
created: '2026-12-25'
description: Kelma (kelma.io) is a managed cloud platform for WordPress and WooCommerce sites, founded in Egypt in 2024 and built for businesses, stores and agencies in the Middle East and North Africa. Each site runs with its own system user, database and PHP workers behind Cloudflare CDN and WAF, managed from the bilingual English/Arabic Kelma Panel. Kelma publishes a REST API covering panel features (sites, domains, DNS, databases, backups, push to live, Git deploys, caching) with an OpenAPI description, bearer tokens scoped by ability, site and expiry, and a remote MCP server for Claude, ChatGPT and other AI assistants.
image: https://kelma.io/wp-content/themes/kelma/assets/svg/kelma-logo-white.svg
json_schemas:
- name: BackupRunList
  property_count: 1
  slug: kelma-io-backup-run-list
- name: Data
  property_count: 1
  slug: kelma-io-data
- name: Me
  property_count: 1
  slug: kelma-io-me
- name: PurgeResult
  property_count: 1
  slug: kelma-io-purge-result
- name: PushStatus
  property_count: 1
  slug: kelma-io-push-status
- name: SiteDetail
  property_count: 1
  slug: kelma-io-site-detail
jsonld:
- class_count: 15
  name: Kelma Io Context
  property_count: 26
  slug: kelma-io-context
layout: provider
modified: '2026-12-25'
name: Kelma
nav: Providers
network: true
overview: 'Kelma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Applications API, Backups API, and 15 more. Tagged areas include Company, WordPress, WooCommerce, Hosting, and Cloud.


  The Kelma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kelma''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: Kelma Plans Pricing
  plan_count: 9
  slug: kelma-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Kelma Rate Limits
  slug: kelma-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Kelma API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: kelma-io-rules
scopes:
- name: Kelma Scopes
  scope_count: 34
  slug: kelma-io-scopes
  summary_line: 34 scopes
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 82.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 54.8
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
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kelma Authentication
  slug: kelma-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Kelma Domain Security
  slug: kelma-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: connect-a-domain
  slug: kelma-io-connect-a-domain
  url: https://artifacts.apis.io/kelma-io/skills/kelma-io-connect-a-domain.md
- name: deploy-from-git
  slug: kelma-io-deploy-from-git
  url: https://artifacts.apis.io/kelma-io/skills/kelma-io-deploy-from-git.md
- name: push-staging-to-live
  slug: kelma-io-push-staging-to-live
  url: https://artifacts.apis.io/kelma-io/skills/kelma-io-push-staging-to-live.md
- name: safe-change-with-snapshot
  slug: kelma-io-safe-change-with-snapshot
  url: https://artifacts.apis.io/kelma-io/skills/kelma-io-safe-change-with-snapshot.md
slug: kelma-io
tags:
- Company
- WordPress
- WooCommerce
- Hosting
- Cloud
- MCP
- Middle East
- AI Agents
website: https://kelma.io/
---
