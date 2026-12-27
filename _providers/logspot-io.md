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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Leapio Agentic Access
  operation_count: 61
  slug: logspot-io-agentic-access
  summary_line: 61 operations · 18 acting
api_count: 1
apis:
- description: 'Hosted, OAuth-secured remote Model Context Protocol server that lets Claude, ChatGPT, Cursor and other MCP clients query Leapio analytics, revenue, companies, groups and profiles, and optionally take '
  name: Leapio MCP Server
  slug: leapio-mcp-server
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: The Actions API from Leapio, for actions.
  name: Leapio Actions API
  slug: logspot-io-actions-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Aggregate counts and breakdowns.
  name: Leapio Analytics API
  slug: logspot-io-analytics-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Organization companies and accounts.
  name: Leapio Companies API
  slug: logspot-io-companies-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Record consent and privacy signals.
  name: Leapio Consent API
  slug: logspot-io-consent-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Ingest and search analytics events.
  name: Leapio Events API
  slug: logspot-io-events-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Associate users with accounts/companies.
  name: Leapio Groups API
  slug: logspot-io-groups-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Person profiles and sessions.
  name: Leapio Identities API
  slug: logspot-io-identities-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Associate visitors with known users.
  name: Leapio Identity API
  slug: logspot-io-identity-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Projects and members.
  name: Leapio Organization API
  slug: logspot-io-organization-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Deletion and export requests for the people in your data (data subject requests, DSR/DSAR).
  name: Leapio Privacy Requests API
  slug: logspot-io-privacy-requests-api
- baseURL: https://api.leapio.com/v1
  baseurl_source: declared
  description: Project revenue reports.
  name: Leapio Revenue API
  slug: logspot-io-revenue-api
artifact_total: 26
asyncapis:
- description: ''
  name: Logspot Io Webhooks
  slug: logspot-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/logspot-io/rate-limits/logspot-io-privacy-requests-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logspot-io-privacy-requests-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/logspot-io/integrations/logspot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/logspot-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/logspot-io/agentic-access/logspot-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logspot-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/logspot-io/rate-limits/logspot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logspot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logspot-io/plans/logspot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logspot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/rules/logspot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/logspot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/vocabulary/logspot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logspot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/logspot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/asyncapi/logspot-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/logspot-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/conventions/logspot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logspot-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/lifecycle/logspot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logspot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/errors/logspot-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logspot-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logspot-io/conformance/logspot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logspot-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logspot-io/llms/logspot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logspot-io-llms.txt
- group: build
  href: https://artifacts.apis.io/logspot-io/mcp/logspot-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/logspot-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/logspot-io/mcp/logspot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/logspot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logspot-io/well-known/logspot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logspot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/logspot-io/hosts/logspot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/logspot-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/logspot-io/vendors/logspot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/logspot-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/logspot-io/packages/logspot-io-packages.yml
  title: ''
  type: SDKs
  url: packages/logspot-io-packages.yml
- group: build
  href: https://artifacts.apis.io/logspot-io/packages/logspot-io-packages.yml
  title: ''
  type: Packages
  url: packages/logspot-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.leapio.com/product/integrations/webhooks
- group: auth
  href: https://artifacts.apis.io/logspot-io/scopes/logspot-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logspot-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/logspot-io/authentication/logspot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logspot-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.leapio.com/
- group: auth
  href: https://artifacts.apis.io/logspot-io/security/logspot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logspot-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.leapio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.leapio.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.leapio.com/docs/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.leapio.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.leapio.com/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leapio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.leapio.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.leapio.com/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leapio.com/legal/website-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leapio.com/legal/saas-agreement
- group: operate
  title: ''
  type: Support
  url: https://www.leapio.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logspot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leapio
- group: other
  title: ''
  type: X
  url: https://x.com/LeapioHQ
- group: build
  title: ''
  type: Integrations
  url: https://www.leapio.com/product/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://www.leapio.com/legal/sub-processors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.leapio.com/legal/data-protection-agreement
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.leapio.com/legal/website-privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.leapio.com/legal/data-protection-agreement
created: '2026-12-25'
description: Leapio (formerly Logspot; logspot.io now redirects to leapio.com) is an AI-native go-to-market analytics platform that brings real-time web and product analytics, identity resolution, company intelligence, buying signals and automated actions together with consent built in. Its public REST API ingests events, identities, group associations and consent from browsers or servers and reads analytics, revenue, company, identity and privacy-request data back out, and it ships a hosted OAuth-secured remote MCP server for Claude, ChatGPT, Cursor and other assistants.
image: https://www.leapio.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.leapio.com over streamable HTTP requiring OAuth; 55 tools listed.
  name: Leapio MCP Server
  slug: leapio-mcp-server
modified: '2026-12-25'
name: Leapio
nav: Providers
network: true
overview: 'Leapio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Actions API, Analytics API, Companies API, and 9 more. Tagged areas include Company, Analytics, Product Analytics, Go-To-Market, and Identity Resolution.


  The Leapio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Leapio''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Leapio Plans Pricing
  plan_count: 4
  slug: logspot-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Leapio Privacy Requests Rate Limits
  slug: logspot-io-privacy-requests-rate-limits
- limit_count: 2
  name: Leapio Rate Limits
  slug: logspot-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Leapio API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: logspot-io-rules
scopes:
- name: Leapio Scopes
  scope_count: 15
  slug: logspot-io-scopes
  summary_line: 15 scopes · clientCredentials
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.18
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
    contract_quality: 63.4
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Leapio Authentication
  slug: logspot-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Leapio Domain Security
  slug: logspot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: account-research
  slug: logspot-io-account-research
  url: https://artifacts.apis.io/logspot-io/skills/logspot-io-account-research.md
- name: analyze-events
  slug: logspot-io-analyze-events
  url: https://artifacts.apis.io/logspot-io/skills/logspot-io-analyze-events.md
- name: privacy-request
  slug: logspot-io-privacy-request
  url: https://artifacts.apis.io/logspot-io/skills/logspot-io-privacy-request.md
- name: track-and-identify
  slug: logspot-io-track-and-identify
  url: https://artifacts.apis.io/logspot-io/skills/logspot-io-track-and-identify.md
slug: logspot-io
tags:
- Company
- Analytics
- Product Analytics
- Go-To-Market
- Identity Resolution
- Revenue Attribution
- MCP
- Consent
website: https://www.leapio.com/
---
