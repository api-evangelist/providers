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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: HeyLinked Agentic Access
  operation_count: 30
  slug: heylinked-io-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server over streamable HTTP exposing the dashboard capabilities as tools, grouped into discovery, lists, crm, campaigns, mail, phone and workspace toolsets. Claude and Ch
  name: HeyLinked MCP Server
  slug: heylinked-mcp
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The campaigns API from HeyLinked, for campaigns.
  name: HeyLinked Campaigns API
  slug: heylinked-io-campaigns-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The companies API from HeyLinked, for companies.
  name: HeyLinked Companies API
  slug: heylinked-io-companies-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The crm API from HeyLinked, for crm.
  name: HeyLinked CRM API
  slug: heylinked-io-crm-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The inquiries API from HeyLinked, for inquiries.
  name: HeyLinked Inquiries API
  slug: heylinked-io-inquiries-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The lists API from HeyLinked, for lists.
  name: HeyLinked Lists API
  slug: heylinked-io-lists-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The me API from HeyLinked, for me.
  name: HeyLinked Me API
  slug: heylinked-io-me-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The options API from HeyLinked, for options.
  name: HeyLinked Options API
  slug: heylinked-io-options-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The people API from HeyLinked, for people.
  name: HeyLinked People API
  slug: heylinked-io-people-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The replies API from HeyLinked, for replies.
  name: HeyLinked Replies API
  slug: heylinked-io-replies-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The saved-searches API from HeyLinked, for saved-searches.
  name: HeyLinked Saved Searches API
  slug: heylinked-io-saved-searches-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The signals API from HeyLinked, for signals.
  name: HeyLinked Signals API
  slug: heylinked-io-signals-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The unlocks API from HeyLinked, for unlocks.
  name: HeyLinked Unlocks API
  slug: heylinked-io-unlocks-api
- baseURL: https://heylinked.io
  baseurl_source: declared
  description: The webhooks API from HeyLinked, for webhooks.
  name: HeyLinked Webhooks API
  slug: heylinked-io-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Heylinked Io Webhooks
  slug: heylinked-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/heylinked-io/agentic-access/heylinked-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heylinked-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/heylinked-io/rate-limits/heylinked-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heylinked-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heylinked-io/plans/heylinked-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heylinked-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/rules/heylinked-io-rules.yml
  title: ''
  type: Spectral
  url: rules/heylinked-io-rules.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/json-ld/heylinked-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heylinked-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/heylinked-io/vocabulary/heylinked-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heylinked-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heylinked-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/asyncapi/heylinked-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heylinked-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/data-model/heylinked-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heylinked-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/heylinked-io/cli/heylinked-io-cli.yml
  title: ''
  type: CLI
  url: cli/heylinked-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/heylinked-io/changelog/heylinked-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heylinked-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/conventions/heylinked-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/heylinked-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/conventions/heylinked-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heylinked-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/heylinked-io/scopes/heylinked-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/heylinked-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/lifecycle/heylinked-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heylinked-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/errors/heylinked-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heylinked-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heylinked-io/conformance/heylinked-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heylinked-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heylinked-io/llms/heylinked-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heylinked-io-llms.txt
- group: build
  href: https://artifacts.apis.io/heylinked-io/mcp/heylinked-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/heylinked-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/heylinked-io/mcp/heylinked-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heylinked-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/heylinked-io/well-known/heylinked-io-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heylinked-io-support-security.txt
- group: auth
  href: https://artifacts.apis.io/heylinked-io/well-known/heylinked-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heylinked-io-security.txt
- group: auth
  href: https://artifacts.apis.io/heylinked-io/well-known/heylinked-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heylinked-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/heylinked-io/well-known/heylinked-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heylinked-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/heylinked-io/hosts/heylinked-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/heylinked-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/heylinked-io/integrations/heylinked-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/heylinked-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/heylinked-io/vendors/heylinked-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/heylinked-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heylinked-io/authentication/heylinked-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heylinked-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/heylinked-io/security/heylinked-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heylinked-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heylinked-io/security/heylinked-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heylinked-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heylinked.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://heylinked.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://heylinked.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://heylinked.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://support.heylinked.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.heylinked.io/
- group: company
  title: ''
  type: Blog
  url: https://heylinked.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heyventurehouse
- group: commercial
  title: ''
  type: Pricing
  url: https://heylinked.io/pricing
- group: start
  title: ''
  type: Login
  url: https://heylinked.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.heylinked.io/login?mode=signup&ref=mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heylinked.io/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heylinked.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://heylinked.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://heylinked.io/status
- group: auth
  title: ''
  type: Security
  url: https://heylinked.io/security
- group: build
  title: ''
  type: Integrations
  url: https://heylinked.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://heylinked.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://heylinked.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://heylinked.io/gdpr
- group: other
  title: ''
  type: ExitAssistance
  url: https://heylinked.io/security
created: '2026-12-25'
description: HeyLinked, a brand of Snatch Co. AG (Biel/Bienne, Switzerland), is a B2B lead generation and omnichannel outbound platform. Teams search companies and decision-makers worldwide with Swiss commercial-register depth, unlock and enrich contact data with credits, and run consent-aware campaigns across email, LinkedIn, phone, WhatsApp, SMS and printed mail with a unified reply inbox. The same capabilities are exposed through a REST API under /api/v1 with an OpenAPI 3.1 description, a remote MCP server with OAuth sign-in, the heylinked CLI on npm, and signed webhooks for replies, bounces and inquiries.
image: https://heylinked.io/og/heylinked.png
jsonld:
- class_count: 1
  name: Heylinked Io Context
  property_count: 1
  slug: heylinked-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at heylinked.io requiring OAuth; 394 tools listed.
  name: HeyLinked MCP Server
  slug: heylinked-mcp-server
modified: '2026-12-25'
name: HeyLinked
nav: Providers
network: true
overview: 'HeyLinked publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Campaigns API, Companies API, CRM API, and 11 more. Tagged areas include Company, Lead Generation, Sales, Outbound, and Email Marketing.


  The HeyLinked catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HeyLinked''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 44 more developer resources.'
plans:
- name: HeyLinked Plans Pricing
  plan_count: 3
  slug: heylinked-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: HeyLinked Rate Limits
  slug: heylinked-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: HeyLinked API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: heylinked-io-rules
scopes:
- name: HeyLinked Scopes
  scope_count: 9
  slug: heylinked-io-scopes
  summary_line: 9 scopes
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.15
      facet: regulatory
      mean: 15.1
      score: 56.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HeyLinked Authentication
  slug: heylinked-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HeyLinked Domain Security
  slug: heylinked-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HeyLinked Vulnerability Disclosure
  slug: heylinked-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: heylinked-io-find-and-unlock-companies
  slug: heylinked-io-find-and-unlock-companies
  url: https://artifacts.apis.io/heylinked-io/skills/heylinked-io-find-and-unlock-companies.md
- name: heylinked-io-handle-replies-and-webhooks
  slug: heylinked-io-handle-replies-and-webhooks
  url: https://artifacts.apis.io/heylinked-io/skills/heylinked-io-handle-replies-and-webhooks.md
- name: heylinked-io-run-a-campaign
  slug: heylinked-io-run-a-campaign
  url: https://artifacts.apis.io/heylinked-io/skills/heylinked-io-run-a-campaign.md
slug: heylinked-io
tags:
- Company
- Lead Generation
- Sales
- Outbound
- Email Marketing
- B2B Data
- MCP
- Switzerland
website: https://heylinked.io/
---
