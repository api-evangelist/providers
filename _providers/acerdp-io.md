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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 3
  name: AceRDP Agentic Access
  operation_count: 76
  slug: acerdp-io-agentic-access
  summary_line: 76 operations · 37 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server at https://acerdp.io/mcp exposing the AceRDP API to AI assistants as tools, prompts and resources, signed in with OAuth 2.1 (dynamic client registration, PKCE) or an '
  name: AceRDP MCP Server
  slug: acerdp-mcp-server
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Your profile, balance, transactions, invoices and top-ups.
  name: AceRDP Account API
  slug: acerdp-io-account-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Extra RAM and disk space for a server. Buying one charges the days left until the server's next renewal; from then on its monthly price is part of every renewal. Memory restarts a running server once;
  name: AceRDP Add Ons API
  slug: acerdp-io-add-ons-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Renewing servers from your balance. Prices include add-ons at their full price; your account discount or the discount for a longer term (never both) applies to the plan's price.
  name: AceRDP Billing API
  slug: acerdp-io-billing-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Plans, operating systems, locations and prices: everything needed to create a server.'
  name: AceRDP Catalog API
  slug: acerdp-io-catalog-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'The panel''s Repair Wizard: run checks on a server that is not reachable, then apply a suggested repair. Runs and repairs happen in the background; poll the diagnostics state while they do.'
  name: AceRDP Diagnostics API
  slug: acerdp-io-diagnostics-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'The same events a webhook receives, read when it suits you: for a script or an AI app that cannot take a webhook. Ask with the `next` cursor of the last answer and you get what happened since, oldest '
  name: AceRDP Events API
  slug: acerdp-io-events-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'More IPv4 addresses for a server, €1 each a month, up to 32. They come from the server''s location and are put on its network by themselves within a few minutes; they stay after a restart, a reinstall '
  name: AceRDP Extra IP addresses API
  slug: acerdp-io-extra-ip-addresses-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Move a server to another country. The server keeps its disk and data but gets a new IP address there. It is offline while it moves, for the time shown in `expected_minutes`.
  name: AceRDP Location API
  slug: acerdp-io-location-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: The Monitoring API from AceRDP, for monitoring.
  name: AceRDP Monitoring API
  slug: acerdp-io-monitoring-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Swap a server's main IPv4 address for another free one at the same location, at no charge. Extra IP addresses stay as they are.
  name: AceRDP New IP address API
  slug: acerdp-io-new-ip-address-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Everything you were told in the last 90 days: the list behind the bell in the panel. To have new ones pushed to you instead, use a webhook.'
  name: AceRDP Notifications API
  slug: acerdp-io-notifications-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Start, shut down and restart servers. Power actions run on the server in the background: send one, then poll the power status until `state` is `succeeded` or `failed`. One action runs per server at a '
  name: AceRDP Power API
  slug: acerdp-io-power-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: An expired server is kept, switched off, for five days. In that time you can renew it (Billing), delete it now (Servers), or start it once for one hour to copy your files off.
  name: AceRDP Recovery API
  slug: acerdp-io-recovery-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'A server''s IP allowlist (while on, only the listed addresses and ports can reach it) and brute-force protection inside the server. Note for the allowlist: `current_ip` in these responses is the addres'
  name: AceRDP Security API
  slug: acerdp-io-security-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: Create, list and manage your servers. Every server is addressed by its id, a UUID returned when it is created.
  name: AceRDP Servers API
  slug: acerdp-io-servers-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Public SSH keys on your account. Every key is put on a Linux server when it is set up or reinstalled, for the server''s own user (`root`, or the one the operating system uses), next to its password. A '
  name: AceRDP SSH keys API
  slug: acerdp-io-ssh-keys-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Read your support tickets and the conversation in each. Opening a ticket and answering one are done in the panel: a technical ticket about a server starts with the Repair Wizard there, which fixes mos'
  name: AceRDP Support API
  slug: acerdp-io-support-api
- baseURL: https://acerdp.io/api/v1
  baseurl_source: declared
  description: 'Have events sent to a URL of yours instead of polling for them. Every notification you see behind the bell in the panel can be delivered: a server that is ready, expiring or has a new address, an aler'
  name: AceRDP Webhooks API
  slug: acerdp-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Acerdp Io Webhooks
  slug: acerdp-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/acerdp-io/agentic-access/acerdp-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acerdp-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/acerdp-io/rate-limits/acerdp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acerdp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acerdp-io/plans/acerdp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acerdp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/rules/acerdp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/acerdp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/json-ld/acerdp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acerdp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/acerdp-io/vocabulary/acerdp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acerdp-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acerdp-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/asyncapi/acerdp-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acerdp-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/data-model/acerdp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acerdp-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/acerdp-io/cli/acerdp-io-cli.yml
  title: ''
  type: CLI
  url: cli/acerdp-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/acerdp-io/changelog/acerdp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acerdp-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/conventions/acerdp-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/acerdp-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/conventions/acerdp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acerdp-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://acerdp.io/api-docs
- group: operate
  title: ''
  type: StatusPage
  url: https://acerdp.io/status
- group: design
  href: https://artifacts.apis.io/acerdp-io/lifecycle/acerdp-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acerdp-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/errors/acerdp-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/acerdp-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/errors/acerdp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acerdp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acerdp-io/conformance/acerdp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acerdp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acerdp-io/llms/acerdp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acerdp-io-llms.txt
- group: other
  href: https://artifacts.apis.io/acerdp-io/a2a/acerdp-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/acerdp-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/acerdp-io/mcp/acerdp-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/acerdp-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/acerdp-io/mcp/acerdp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acerdp-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/acerdp-io/well-known/acerdp-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acerdp-io-security.txt
- group: agent
  href: https://artifacts.apis.io/acerdp-io/well-known/acerdp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acerdp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/acerdp-io/hosts/acerdp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/acerdp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/acerdp-io/integrations/acerdp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/acerdp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/acerdp-io/vendors/acerdp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/acerdp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/acerdp-io/packages/acerdp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/acerdp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/acerdp-io/packages/acerdp-io-packages.yml
  title: ''
  type: Packages
  url: packages/acerdp-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://acerdp.io/blog/category/security
- group: auth
  href: https://artifacts.apis.io/acerdp-io/authentication/acerdp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acerdp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acerdp-io/security/acerdp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acerdp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acerdp-io/security/acerdp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acerdp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acerdp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://acerdp.io/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://acerdp.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://acerdp.io/knowledgebase/category/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://acerdp.io/knowledgebase
- group: company
  title: ''
  type: Blog
  url: https://acerdp.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://acerdp.io/blog/feed
- group: operate
  title: ''
  type: ChangeLog
  url: https://acerdp.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://acerdp.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://acerdp.io/register
- group: start
  title: ''
  type: Login
  url: https://acerdp.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acerdp.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acerdp.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acerdp-llc
- group: other
  title: ''
  type: APICatalog
  url: https://acerdp.io/.well-known/api-catalog
- group: other
  title: ''
  type: X-Announcements
  url: https://acerdp.io/announcements
- group: other
  title: ''
  type: X-TelegramBot
  url: https://t.me/AceRDP_bot
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://acerdp.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://acerdp.io/privacy-policy
created: '2026-12-24'
description: AceRDP sells Windows RDP servers and Linux VPS on AMD Ryzen 9 9950X hardware with DDR5 memory and NVMe storage, in Amsterdam (Netherlands), Coventry (United Kingdom) and Dallas (United States). Servers are prepaid from an account balance and managed from the AceRDP control panel, a REST API at acerdp.io/api/v1 covering ordering, power, renewals, upgrades, add-ons, firewall, repair diagnostics, billing, webhooks and an events feed, a remote OAuth-protected MCP server for AI assistants, official JavaScript, Python, PHP and Go client libraries with an acerdp command-line tool, and a Telegram bot.
image: https://acerdp.io/assets/site/logo.svg
jsonld:
- class_count: 1
  name: Acerdp Io Context
  property_count: 4
  slug: acerdp-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at acerdp.io requiring OAuth; 15 tools listed.
  name: AceRDP MCP Server
  slug: acerdp-mcp-server
modified: '2026-12-24'
name: AceRDP
nav: Providers
network: true
overview: 'AceRDP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Add Ons API, Billing API, and 16 more. Tagged areas include Company, Cloud Hosting, VPS, Windows RDP, and Virtual Machines.


  The AceRDP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AceRDP''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 46 more developer resources.'
plans:
- name: AceRDP Plans Pricing
  plan_count: 8
  slug: acerdp-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: AceRDP Rate Limits
  slug: acerdp-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AceRDP API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 9
  slug: acerdp-io-rules
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AceRDP Authentication
  slug: acerdp-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AceRDP Domain Security
  slug: acerdp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AceRDP Vulnerability Disclosure
  slug: acerdp-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: acerdp-io-fix-unreachable-server
  slug: acerdp-io-fix-unreachable-server
  url: https://artifacts.apis.io/acerdp-io/skills/acerdp-io-fix-unreachable-server.md
- name: acerdp-io-order-a-server
  slug: acerdp-io-order-a-server
  url: https://artifacts.apis.io/acerdp-io/skills/acerdp-io-order-a-server.md
- name: acerdp-io-renew-due-servers
  slug: acerdp-io-renew-due-servers
  url: https://artifacts.apis.io/acerdp-io/skills/acerdp-io-renew-due-servers.md
slug: acerdp-io
tags:
- Company
- Cloud Hosting
- VPS
- Windows RDP
- Virtual Machines
- Infrastructure
- MCP
- Webhook
website: https://acerdp.io/
---
