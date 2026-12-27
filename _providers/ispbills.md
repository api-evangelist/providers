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
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ISPbills Agentic Access
  operation_count: 1
  slug: ispbills-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://app.ispbills.com/api/v2
  baseurl_source: declared
  description: REST API v2 for ISP operators covering customers, bills and payments, service packages, network inventory (routers, OLTs, ONUs, IPv4 pools), Zabbix and device monitoring, SMS sending and broadcasts, V
  name: ISPbills Public API
  slug: ispbills-public-api
- description: Read-only remote MCP server (streamable HTTP, no authentication) for ISPbills public product information, documentation, pricing, support links and visitor locale/currency.
  name: ISPbills Public MCP Server
  slug: ispbills-public-mcp-server
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/ispbills/rate-limits/ispbills-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ispbills-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ispbills/vocabulary/ispbills-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ispbills-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ispbills/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ispbills/conventions/ispbills-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ispbills-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ispbills/scopes/ispbills-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ispbills-scopes.yml
- group: design
  href: https://artifacts.apis.io/ispbills/lifecycle/ispbills-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ispbills-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ispbills/mcp/ispbills-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ispbills-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ispbills/mcp/ispbills-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ispbills-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ispbills/authentication/ispbills-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ispbills-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ispbills/well-known/ispbills-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispbills-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/ispbills/agentic-access/ispbills-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ispbills-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ispbills/plans/ispbills-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ispbills-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ispbills/changelog/ispbills-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ispbills-changelog.yml
- group: design
  href: https://artifacts.apis.io/ispbills/errors/ispbills-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ispbills-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ispbills/conformance/ispbills-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ispbills-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ispbills/llms/ispbills-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ispbills-llms.txt
- group: other
  href: https://artifacts.apis.io/ispbills/a2a/ispbills-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ispbills-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ispbills/well-known/ispbills-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispbills-security.txt
- group: auth
  href: https://artifacts.apis.io/ispbills/well-known/ispbills-doc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispbills-doc-security.txt
- group: auth
  href: https://artifacts.apis.io/ispbills/well-known/ispbills-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ispbills-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/ispbills/well-known/ispbills-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ispbills-well-known.yml
- group: other
  href: https://artifacts.apis.io/ispbills/hosts/ispbills-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ispbills-hosts.yml
- group: other
  href: https://artifacts.apis.io/ispbills/vendors/ispbills-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ispbills-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ispbills.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://ispbills.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://ispbills.com/status/
- group: auth
  title: ''
  type: Security
  url: https://ispbills.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ispbills.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ispbills.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.ispbills.com/login
- group: other
  title: ''
  type: Leadership
  url: https://ispbills.com/about/team/lupael/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ispbills.com/docs/en/api_management/
- group: docs
  title: ''
  type: APIReference
  url: https://ispbills.com/api-guide.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://ispbills.com/docs/en/changelog/
- group: company
  title: ''
  type: Blog
  url: https://blog.ispbills.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://ispbills.com/docs/en/getting_started/
- group: auth
  href: https://artifacts.apis.io/ispbills/security/ispbills-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ispbills-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ispbills/security/ispbills-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ispbills-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ispbills.com
- group: docs
  title: ''
  type: Documentation
  url: https://ispbills.com/docs/en/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ispbills.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: ISPbills is a connected operating platform for internet service providers that unifies subscriber billing, invoices and payments, FreeRADIUS AAA, MikroTik RouterOS, PPPoE and Hotspot, OLT and ONU fiber provisioning, NOC monitoring, SMS messaging, VPN accounts, accounting and complaint ticketing, with regional payment channels such as bKash, Nagad, UPI and M-Pesa. Developers integrate through the ISPbills Public API v2 (customers, billing, packages, network inventory, monitoring, SMS, VPN and webhook registrations) with owner-provisioned client credentials, and agents can reach a read-only public MCP server and an A2A agent card.
image: https://ispbills.com/wp-content/themes/ispilot-d360/assets/img/app-dashboard-marketing-demo-2026-10-02-v2.webp
layout: provider
mcp_servers:
- description: Remote MCP server at app.ispbills.com; 2 tools listed.
  name: ISPbills Public MCP Server
  slug: ispbills-public-mcp-server
modified: '2026-12-03'
name: ISPbills
nav: Providers
network: true
overview: 'ISPbills publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Company, ISP, Billing, RADIUS, and Network Operations.


  The ISPbills catalog on APIs.io includes 1 Spectral governance ruleset.


  ISPbills'' developer surface includes authentication, changelog, support, pricing, API reference, engineering blog, getting-started guide, and 34 more developer resources.'
plans:
- name: ISPbills Plans Pricing
  plan_count: 8
  slug: ispbills-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: ISPbills Rate Limits
  slug: ispbills-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: ISPbills — provider rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: ispbills-provider-rules
scopes:
- name: ISPbills Scopes
  scope_count: 11
  slug: ispbills-scopes
  summary_line: 11 scopes
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.5
    catalog_earned_first_party: 20.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 71.1
    contract_quality: 71.1
    developer_ergonomics: 57.6
    discoverability: 93.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ispbills/ispbills-2026-12-08T221400.png
security:
- kind: authentication
  name: ISPbills Authentication
  slug: ispbills-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ISPbills Domain Security
  slug: ispbills-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ISPbills Vulnerability Disclosure
  slug: ispbills-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: create-bill
  slug: ispbills-create-bill
  url: https://artifacts.apis.io/ispbills/skills/ispbills-create-bill.md
- name: customer-billing-lookup
  slug: ispbills-customer-billing-lookup
  url: https://artifacts.apis.io/ispbills/skills/ispbills-customer-billing-lookup.md
- name: send-sms
  slug: ispbills-send-sms
  url: https://artifacts.apis.io/ispbills/skills/ispbills-send-sms.md
slug: ispbills
tags:
- Company
- ISP
- Billing
- RADIUS
- Network Operations
- Mikro Tik
- FTTH
- MCP
website: https://ispbills.com
---
