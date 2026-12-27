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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Node4 Agentic Access
  operation_count: 55
  slug: node4-io-agentic-access
  summary_line: 55 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server that lets Claude, Cursor, ChatGPT, VS Code or any MCP client read a Node4 account (proxies, connection limits, bandwidth, plans, invoices, tickets) after OAuth sign-in, with c
  name: Node4 MCP Connector
  slug: node4-mcp-connector
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: Status, subscription, profile, order history, notifications, auto top-up and usage alert settings.
  name: Node4 Account API
  slug: node4-io-account-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: Account credit, invoices and invoice PDFs.
  name: Node4 Billing API
  slug: node4-io-billing-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: 'Proxy credentials (sub-accounts): named username/password logins with their own connection guideline and their own bandwidth cap, enforced per UTC calendar month. Made for agencies delegating access p'
  name: Node4 Credentials API
  slug: node4-io-credentials-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: 'Rotating and residential gateways: endpoints, ready-to-use proxy strings and live connection counts.'
  name: Node4 Gateways API
  slug: node4-io-gateways-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: 'Location coverage: the countries, states and cities exits are available in.'
  name: Node4 Geo API
  slug: node4-io-geo-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: Addresses allowed to use IP-authenticated proxies.
  name: Node4 IP whitelist API
  slug: node4-io-ip-whitelist-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: List, export, health-check, refresh and replace the proxies on your account.
  name: Node4 Proxies API
  slug: node4-io-proxies-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: The plan catalog, buying plans and add-ons with a saved card or Bitcoin, and order status.
  name: Node4 Purchasing API
  slug: node4-io-purchasing-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: Separate logins per client or project, each with its own monthly bandwidth cap and usage.
  name: Node4 Sub Users API
  slug: node4-io-sub-users-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: 'Ticket administration. Unlike every other endpoint here, these are NOT self-scoped: they require admin permissions and operate across accounts. An ordinary customer key cannot call them.'
  name: Node4 Support (restricted) API
  slug: node4-io-support-restricted-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: 'Bandwidth and request history: totals, per proxy, hourly and daily.'
  name: Node4 Usage API
  slug: node4-io-usage-api
- baseURL: https://node4.io/api/v1
  baseurl_source: declared
  description: Register HTTPS endpoints that receive signed event deliveries. The events and their payloads are listed under `webhooks` in this document.
  name: Node4 Webhooks API
  slug: node4-io-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Node4 Io Webhooks
  slug: node4-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/node4-io/agentic-access/node4-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/node4-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/node4-io/rate-limits/node4-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/node4-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/node4-io/plans/node4-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/node4-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/node4-io/rules/node4-io-rules.yml
  title: ''
  type: Spectral
  url: rules/node4-io-rules.yml
- group: design
  href: https://artifacts.apis.io/node4-io/vocabulary/node4-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/node4-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/node4-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/node4-io/asyncapi/node4-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/node4-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/node4-io/changelog/node4-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/node4-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/node4-io/conventions/node4-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/node4-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/node4-io/conventions/node4-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/node4-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/node4-io/scopes/node4-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/node4-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/node4-io/lifecycle/node4-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/node4-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/node4-io/errors/node4-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/node4-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/node4-io/conformance/node4-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/node4-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/node4-io/llms/node4-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/node4-io-llms.txt
- group: build
  href: https://artifacts.apis.io/node4-io/mcp/node4-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/node4-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/node4-io/well-known/node4-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/node4-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/node4-io/hosts/node4-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/node4-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/node4-io/integrations/node4-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/node4-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/node4-io/vendors/node4-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/node4-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/node4-io/authentication/node4-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/node4-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/node4-io/security/node4-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/node4-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://node4.io/
- group: docs
  title: ''
  type: Documentation
  url: https://node4.io/help
- group: start
  title: ''
  type: GettingStarted
  url: https://node4.io/help/getting-started-with-the-node4-api
- group: operate
  title: ''
  type: Support
  url: https://node4.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://node4.io/help
- group: company
  title: ''
  type: Blog
  url: https://node4.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://node4.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Node4-io
- group: commercial
  title: ''
  type: Pricing
  url: https://node4.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://node4.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://node4.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://node4.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://node4.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://node4.io/status
- group: agent
  title: ''
  type: LLMsTxt
  url: https://node4.io/llms.txt
- group: company
  title: ''
  type: About
  url: https://node4.io/about
- group: operate
  title: ''
  type: Contact
  url: https://node4.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://node4.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://node4.io/privacy
created: '2026-12-25'
description: 'Node4 (node4.io), operated by Tekari LLC, sells HTTP(S) and SOCKS5 proxies for web scraping, data collection, price monitoring and market research: dedicated and shared datacenter IPs from blocks it owns in the United States, Italy and Spain, rotating datacenter and unmetered gateways, and residential proxies. It publishes a management REST API at https://node4.io/api/v1 with an OpenAPI 3.1 contract, scoped Bearer keys, webhooks and idempotent purchasing, plus a hosted remote MCP connector at https://node4.io/mcp that AI assistants reach with OAuth sign-in.'
image: https://node4.io/og-image.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at node4.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: Node4 MCP Connector
  slug: node4-mcp-connector
modified: '2026-12-25'
name: Node4
nav: Providers
network: true
overview: 'Node4 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Billing API, Credentials API, and 10 more. Tagged areas include Company, Proxies, Web Scraping, Datacenter Proxies, and Residential Proxies.


  The Node4 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Node4''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Node4 Plans Pricing
  plan_count: 6
  slug: node4-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Node4 Rate Limits
  slug: node4-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Node4 API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: node4-io-rules
scopes:
- name: Node4 Scopes
  scope_count: 15
  slug: node4-io-scopes
  summary_line: 15 scopes
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Node4 Authentication
  slug: node4-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Node4 Domain Security
  slug: node4-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: manage-ip-whitelist
  slug: node4-io-manage-ip-whitelist
  url: https://artifacts.apis.io/node4-io/skills/node4-io-manage-ip-whitelist.md
- name: monitor-usage-and-alerts
  slug: node4-io-monitor-usage-and-alerts
  url: https://artifacts.apis.io/node4-io/skills/node4-io-monitor-usage-and-alerts.md
- name: provision-proxies-via-api
  slug: node4-io-provision-proxies-via-api
  url: https://artifacts.apis.io/node4-io/skills/node4-io-provision-proxies-via-api.md
- name: replace-a-proxy-ip
  slug: node4-io-replace-a-proxy-ip
  url: https://artifacts.apis.io/node4-io/skills/node4-io-replace-a-proxy-ip.md
slug: node4-io
tags:
- Company
- Proxies
- Web Scraping
- Datacenter Proxies
- Residential Proxies
- Networking
- MCP
- Data Collection
website: https://node4.io/
---
