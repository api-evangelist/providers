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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LotsTech Agentic Access
  operation_count: 14
  slug: lotstech-com-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.lotstech.com
  baseurl_source: declared
  description: account endpoints of the LotsTech API.
  name: LotsTech Account API
  slug: lotstech-com-account-api
- baseURL: https://api.lotstech.com
  baseurl_source: declared
  description: billing endpoints of the LotsTech API.
  name: LotsTech Billing API
  slug: lotstech-com-billing-api
- baseURL: https://api.lotstech.com
  baseurl_source: declared
  description: credits endpoints of the LotsTech API.
  name: LotsTech Credits API
  slug: lotstech-com-credits-api
- description: Remote MCP server (Streamable HTTP) exposing the LotsTech billing, subscription, credits, entitlement and connected-app operations as agent tools; sign in with OAuth 2.1 + PKCE and dynamic client regi
  name: LotsTech MCP Server
  slug: lotstech-com-mcp
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/lotstech-com/rate-limits/lotstech-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lotstech-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/errors/lotstech-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotstech-com-error-codes.yml
- group: other
  href: https://artifacts.apis.io/lotstech-com/capabilities/lotstech-com-capability-edges.yml
  title: LotsTech Business Capability Map
  type: CapabilityMap
  url: capabilities/lotstech-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lotstech-com/agentic-access/lotstech-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lotstech-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lotstech-com/plans/lotstech-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotstech-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/rules/lotstech-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotstech-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/json-ld/lotstech-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotstech-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotstech-com/vocabulary/lotstech-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotstech-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lotstech-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/data-model/lotstech-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotstech-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotstech-com/changelog/lotstech-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotstech-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/conventions/lotstech-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lotstech-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/conventions/lotstech-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lotstech-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lotstech.com
- group: design
  href: https://artifacts.apis.io/lotstech-com/lifecycle/lotstech-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lotstech-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/errors/lotstech-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lotstech-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lotstech-com/conformance/lotstech-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotstech-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotstech-com/llms/lotstech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotstech-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotstech-com/well-known/lotstech-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotstech-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotstech-com/well-known/lotstech-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotstech-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/lotstech-com/well-known/lotstech-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotstech-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotstech-com/well-known/lotstech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotstech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotstech-com/hosts/lotstech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotstech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotstech-com/vendors/lotstech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotstech-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.lotstech.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lotstech.com/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lotstech.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotstech.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotstech.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lotstech-com/scopes/lotstech-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lotstech-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lotstech-com/authentication/lotstech-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lotstech-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lotstech-com/security/lotstech-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotstech-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotstech-com/security/lotstech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotstech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lotstech.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.lotstech.com/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lotstech.com/api
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lotstech.com/help
- group: agent
  title: ''
  type: MCPDirectory
  url: https://www.lotstech.com/mcp
created: '2026-12-08'
description: 'LotsTech (LotsTech AI Solutions Private Limited, Tamil Nadu, India) makes AI business software for people and AI agents: apps for a business such as website, online store, Google Business Profile, business email, social media, CRM and invoicing, sold as the LotsTech for Business and LotsTech for Founders suites or app by app. The LotsTech API is the unified billing, subscriptions, credits, entitlements and checkout service behind every Lots app, published as an OpenAPI 3.1 contract at api.lotstech.com with API-key or OAuth access, and the same features are exposed to AI agents through a remote MCP server at https://api.lotstech.com/mcp (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration). Sibling products such as LotsAgent (lotsagent.com) run their own APIs and MCP servers.'
image: https://www.lotstech.com/og-image.png
jsonld:
- class_count: 1
  name: Lotstech Com Context
  property_count: 2
  slug: lotstech-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.lotstech.com over streamable HTTP requiring OAuth; 14 tools listed.
  name: LotsTech MCP server
  slug: lotstech-mcp-server
modified: '2026-12-18'
name: LotsTech
nav: Providers
network: true
overview: 'LotsTech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Billing API, Credits API, and 1 more. Tagged areas include AI Business Software, Small Business, Founder, CRM, and Invoicing.


  The LotsTech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsTech''s developer surface includes changelog, support, pricing, API reference, authentication, documentation, and 35 more developer resources.'
plans:
- name: LotsTech Plans Pricing
  plan_count: 19
  slug: lotstech-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 15
  name: LotsTech Rate Limits
  slug: lotstech-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: LotsTech API Rules
  rule_count: 70
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 1
  slug: lotstech-com-rules
scopes:
- name: LotsTech Scopes
  scope_count: 11
  slug: lotstech-com-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 66.7
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LotsTech Authentication
  slug: lotstech-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: LotsTech Domain Security
  slug: lotstech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsTech Vulnerability Disclosure
  slug: lotstech-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lotstech-com-manage-user-credits
  slug: lotstech-com-manage-user-credits
  url: https://artifacts.apis.io/lotstech-com/skills/lotstech-com-manage-user-credits.md
slug: lotstech-com
tags:
- AI Business Software
- Small Business
- Founder
- CRM
- Invoicing
- MCP
- Billing
- Subscription
- AI Agents
website: https://www.lotstech.com
---
