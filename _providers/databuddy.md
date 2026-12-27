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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 2
  name: Databuddy Agentic Access
  operation_count: 197
  slug: databuddy-agentic-access
  summary_line: 197 operations · 115 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'Basket API for server-side custom event tracking (POST /track, /identify, /group, /errors) with authentication, payloads and batching, documented at docs/api/events; listed in the provider''s RFC 9727 '
  name: Databuddy Events Ingestion API
  slug: databuddy-events-ingestion-api
- description: Model Context Protocol Streamable HTTP server for asking about Databuddy analytics from Claude, Cursor, Codex, ChatGPT and other MCP clients, with OAuth sign-in or an API key for headless use.
  name: Databuddy MCP Server
  slug: databuddy-mcp-server
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Alert rules and notifications for metrics and conditions across your organization.
  name: Databuddy Alerts API
  slug: databuddy-alerts-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Timeline annotations for marking events on charts. Create, update, and delete annotations tied to specific time ranges and chart contexts. Lists also include the linked GitHub repository''s production '
  name: Databuddy Annotations API
  slug: databuddy-annotations-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Create, list, update, revoke, and verify API keys. Managing keys requires organization membership with website configure permission, and API keys can't manage other API keys. Any valid key can describ
  name: Databuddy API keys API
  slug: databuddy-api-keys-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Autocomplete suggestions for analytics filters: page paths, custom events, browsers, countries, UTM params, and more. Used to power filter dropdowns and search.'
  name: Databuddy Autocomplete API
  slug: databuddy-autocomplete-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Whether each error group on a website is open, ignored or resolved, and marking one resolved, ignored or open again. API keys require read:data for the website to read statuses and manage:websites to '
  name: Databuddy Errors API
  slug: databuddy-errors-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Submit and manage product feedback tied to your organization.
  name: Databuddy Feedback API
  slug: databuddy-feedback-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Feature flags for gradual rollouts and A/B testing. Create, update, and evaluate flags scoped to websites or organizations.
  name: Databuddy Flags API
  slug: databuddy-flags-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Funnel conversion analysis. Define multi-step funnels, track conversions, and analyze funnel performance by referrer.
  name: Databuddy Funnels API
  slug: databuddy-funnels-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Conversion goals and analytics. Define goals (custom events, pageviews and more), track conversions, and retrieve goal analytics.
  name: Databuddy Goals API
  slug: databuddy-goals-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Accounts: the companies, workspaces or teams your users belong to, named with group(). List and search them, read one account''s members, progress, reviews and what needs attention, and record what you'
  name: Databuddy Groups API
  slug: databuddy-groups-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Short link creation and management. Create, list, update, and delete short links with custom slugs. API keys require read:links or write:links scope.
  name: Databuddy Links API
  slug: databuddy-links-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Organization management: avatar, invitations, billing context, and usage.'
  name: Databuddy Organizations API
  slug: databuddy-organizations-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Access, export, and erasure of one website visitor's data, for data subject requests, and erasure of one group's data, such as a deleted customer organization.
  name: Databuddy Privacy API
  slug: databuddy-privacy-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Identified users of a website: find one by email, read a profile with its browsers, its traits and their history. API keys require read:data for the website.'
  name: Databuddy Profiles API
  slug: databuddy-profiles-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Find and watch session recordings by identified-user email, current traits, recording start time, and behavior. API keys require read:data and access to the website.
  name: Databuddy Replays API
  slug: databuddy-replays-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Upload your build's JavaScript source maps from CI so error stacks show original files, lines and functions. Uploading, listing and deleting maps needs write:source_maps; symbolicating a stack needs r
  name: Databuddy Source maps API
  slug: databuddy-source-maps-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Read-only SQL over one website's analytics, for scripts and agents that need more than the query types return. API keys require read:data for the website.
  name: Databuddy SQL API
  slug: databuddy-sql-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Public status pages, incidents, and monitor visibility settings. API keys require read:status_pages or write:status_pages scope.
  name: Databuddy Status pages API
  slug: databuddy-status-pages-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Audience targeting for feature flags. Define target groups by rules (country, referrer, etc.) and use them to target flag rollouts.
  name: Databuddy Target groups API
  slug: databuddy-target-groups-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Tracker script version metadata and integrity hashes for supported client integrations.
  name: Databuddy Tracker API
  slug: databuddy-tracker-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: Uptime monitor creation, updates, pause/resume controls, and manual checks. API keys require read:monitors or write:monitors scope.
  name: Databuddy Uptime API
  slug: databuddy-uptime-api
- baseURL: https://api.databuddy.cc
  baseurl_source: declared
  description: 'Website management: create, list, update, delete websites; transfer between organizations; configure settings, tracking, and data export.'
  name: Databuddy Websites API
  slug: databuddy-websites-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/databuddy/agentic-access/databuddy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/databuddy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/databuddy/rate-limits/databuddy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/databuddy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/databuddy/plans/databuddy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/databuddy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/databuddy/rules/databuddy-rules.yml
  title: ''
  type: Spectral
  url: rules/databuddy-rules.yml
- group: design
  href: https://artifacts.apis.io/databuddy/vocabulary/databuddy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/databuddy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/databuddy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/databuddy/changelog/databuddy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/databuddy-changelog.yml
- group: design
  href: https://artifacts.apis.io/databuddy/conventions/databuddy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/databuddy-conventions.yml
- group: design
  href: https://artifacts.apis.io/databuddy/conventions/databuddy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/databuddy-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.databuddy.cc/trust
- group: auth
  href: https://artifacts.apis.io/databuddy/security/databuddy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/databuddy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/scopes/databuddy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/databuddy-scopes.yml
- group: operate
  href: https://artifacts.apis.io/databuddy/lifecycle/databuddy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/databuddy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/databuddy/lifecycle/databuddy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/databuddy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/databuddy/errors/databuddy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/databuddy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/databuddy/errors/databuddy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/databuddy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/databuddy/conformance/databuddy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/databuddy-conformance.yml
- group: other
  href: https://artifacts.apis.io/databuddy/overlays/databuddy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/databuddy-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/databuddy/llms/databuddy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/databuddy-llms.txt
- group: other
  href: https://artifacts.apis.io/databuddy/a2a/databuddy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/databuddy-a2a.yml
- group: build
  href: https://artifacts.apis.io/databuddy/mcp/databuddy-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/databuddy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/databuddy/mcp/databuddy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/databuddy-mcp.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/well-known/databuddy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databuddy-security.txt
- group: auth
  href: https://artifacts.apis.io/databuddy/well-known/databuddy-preview-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/databuddy-preview-security.txt
- group: agent
  href: https://artifacts.apis.io/databuddy/well-known/databuddy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/databuddy-well-known.yml
- group: other
  href: https://artifacts.apis.io/databuddy/hosts/databuddy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/databuddy-hosts.yml
- group: build
  href: https://artifacts.apis.io/databuddy/integrations/databuddy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/databuddy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/databuddy/vendors/databuddy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/databuddy-vendors.yml
- group: build
  href: https://artifacts.apis.io/databuddy/packages/databuddy-packages.yml
  title: ''
  type: SDKs
  url: packages/databuddy-packages.yml
- group: build
  href: https://artifacts.apis.io/databuddy/packages/databuddy-packages.yml
  title: ''
  type: Packages
  url: packages/databuddy-packages.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/authentication/databuddy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/databuddy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/security/databuddy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/databuddy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/security/databuddy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/databuddy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/databuddy/security/databuddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/databuddy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.databuddy.cc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.databuddy.cc/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.databuddy.cc/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.databuddy.cc/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.databuddy.cc/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.databuddy.cc/contact
- group: company
  title: ''
  type: Blog
  url: https://www.databuddy.cc/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.databuddy.cc/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.databuddy.cc/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.databuddy.cc/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.databuddy.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.databuddy.cc/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/databuddy-analytics
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/JTk7a38tCZ
- group: other
  title: ''
  type: X
  url: https://x.com/trydatabuddy
- group: start
  title: ''
  type: SignUp
  url: https://app.databuddy.cc/register
created: '2026-12-15'
description: Databuddy (Databuddy Analytics, Inc., a Y Combinator-backed company) is a privacy-first, cookieless web and product analytics platform that watches metrics and customers and alerts teams in Slack about what changed, who it affects, why and what to do. Developers install it via SDKs, track events, and query their data through a REST API and an MCP server; the project is open source and can be self-hosted.
image: https://www.databuddy.cc/og/pages/home/image.jpg?v=9c262c39c978482d
layout: provider
mcp_servers:
- description: 'Web and product analytics: traffic, funnels, errors, Web Vitals, replays, and why a metric moved.'
  name: Databuddy MCP Server
  slug: cc-databuddy-databuddy
modified: '2026-12-15'
name: Databuddy
nav: Providers
network: true
overview: 'Databuddy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Alerts API, Annotations API, API keys API, and 21 more. Tagged areas include Company, Analytics, Web Analytics, Product Analytics, and Privacy.


  The Databuddy catalog on APIs.io includes 1 Spectral governance ruleset.


  Databuddy''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 43 more developer resources.'
plans:
- name: Databuddy Plans Pricing
  plan_count: 6
  slug: databuddy-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 11
  name: Databuddy Rate Limits
  slug: databuddy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Databuddy API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: databuddy-rules
scopes:
- name: Databuddy Scopes
  scope_count: 15
  slug: databuddy-scopes
  summary_line: 15 scopes
score:
  band: exemplar
  composite: 70.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.9
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 65.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Databuddy Authentication
  slug: databuddy-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Databuddy Domain Security
  slug: databuddy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Databuddy Vulnerability Disclosure
  slug: databuddy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Databuddy Trust Center
  slug: databuddy-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 5
skills:
- name: build-and-analyze-a-funnel
  slug: databuddy-build-and-analyze-a-funnel
  url: https://artifacts.apis.io/databuddy/skills/databuddy-build-and-analyze-a-funnel.md
- name: databuddy
  slug: databuddy-provider-skill
  url: https://artifacts.apis.io/databuddy/skills/databuddy-provider-skill.md
- name: query-analytics-with-sql
  slug: databuddy-query-analytics-with-sql
  url: https://artifacts.apis.io/databuddy/skills/databuddy-query-analytics-with-sql.md
- name: run-a-feature-flag-experiment
  slug: databuddy-run-a-feature-flag-experiment
  url: https://artifacts.apis.io/databuddy/skills/databuddy-run-a-feature-flag-experiment.md
- name: track-a-short-link-campaign
  slug: databuddy-track-a-short-link-campaign
  url: https://artifacts.apis.io/databuddy/skills/databuddy-track-a-short-link-campaign.md
slug: databuddy
tags:
- Company
- Analytics
- Web Analytics
- Product Analytics
- Privacy
- Open Source
- Observability
- MCP
website: https://www.databuddy.cc
---
