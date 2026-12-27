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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 41.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote Model Context Protocol server that lets Claude, ChatGPT, Codex and other MCP clients work on an Atarim workspace as the signed-in user: tasks, sites and pages, reviews, workflows (Jobs), AI exp'
  name: Atarim MCP
  slug: atarim-mcp
- description: Outgoing webhooks that expose Atarim task, comment, status, priority, assignment, tag, email, form, graphic and website events for polling by automation tools, and incoming webhooks that accept POST a
  name: Atarim Webhooks
  slug: atarim-webhooks
artifact_total: 11
asyncapis:
- description: ''
  name: Atarim Io Webhooks
  slug: atarim-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/atarim-io/conformance/atarim-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atarim-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/atarim-io/plans/atarim-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atarim-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atarim-io/asyncapi/atarim-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atarim-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/atarim-io/changelog/atarim-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atarim-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/atarim-io/conventions/atarim-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atarim-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://atarim.io/trust/
- group: auth
  href: https://artifacts.apis.io/atarim-io/security/atarim-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/atarim-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/authentication/atarim-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atarim-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/scopes/atarim-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/atarim-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/RKLEWfGk0W
- group: design
  href: https://artifacts.apis.io/atarim-io/lifecycle/atarim-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atarim-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/atarim-io/llms/atarim-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atarim-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/atarim-io/mcp/atarim-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atarim-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/well-known/atarim-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atarim-io-security.txt
- group: agent
  href: https://artifacts.apis.io/atarim-io/well-known/atarim-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atarim-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/atarim-io/hosts/atarim-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/atarim-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/atarim-io/integrations/atarim-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/atarim-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atarim-io/vendors/atarim-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/atarim-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/atarim-io/packages/atarim-io-packages.yml
  title: ''
  type: SDKs
  url: packages/atarim-io-packages.yml
- group: build
  href: https://artifacts.apis.io/atarim-io/packages/atarim-io-packages.yml
  title: ''
  type: Packages
  url: packages/atarim-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/security/atarim-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atarim-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/security/atarim-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atarim-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atarim-io/security/atarim-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atarim-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atarim.io/
- group: docs
  title: ''
  type: Documentation
  url: https://atarim.io/help/
- group: operate
  title: ''
  type: Support
  url: https://atarim.io/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://atarim.io/help/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://atarim.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://atarim.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://atarim.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.atarim.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.atarim.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atarim.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atarim.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://atarim.io/press/
- group: operate
  title: ''
  type: Roadmap
  url: https://innovation.atarim.io/b/kvjxx90e/feature-ideas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atarim
- group: build
  title: ''
  type: Integrations
  url: https://atarim.io/product/integrations/
- group: other
  title: ''
  type: X
  url: https://x.com/atarim_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atarim-io/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Atarim-io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://atarim.io/platform-privacy-notice/
- group: other
  title: ''
  type: DataResidency
  url: https://atarim.io/platform-privacy-notice/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://atarim.io/platform-privacy-notice/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.atarim.io/mcp
  - status: 200
    url: https://atarim.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Atarim (WP FeedBack Limited, UK) is an AI web agency platform for agencies, freelancers and in-house web teams: six AI specialists design, write, fix and ship work on client WordPress and Duda sites under the agency''s brand, with visual client feedback, care plans and an approval queue. Developers and AI assistants reach it through the remote Atarim MCP server (OAuth) and through outgoing and incoming webhooks, plus Zapier, Make and Pabbly integrations and a first-party WordPress plugin.'
image: https://atarim.io/wp-content/uploads/2026/06/atarim-v5-homepage-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.atarim.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: Atarim MCP
  slug: atarim-mcp
modified: '2026-12-24'
name: Atarim
nav: Providers
network: true
overview: 'Atarim is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, WordPress, and Web Agencies.


  The Atarim catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Atarim''s developer surface includes changelog, authentication, documentation, support, getting-started guide, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Atarim Plans Pricing
  plan_count: 3
  slug: atarim-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Atarim Rate Limits
  slug: atarim-io-rate-limits
scopes:
- name: Atarim Scopes
  scope_count: 1
  slug: atarim-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    base: 51.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 78.3
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Atarim Authentication
  slug: atarim-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Atarim Domain Security
  slug: atarim-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Atarim Vulnerability Disclosure
  slug: atarim-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Atarim Trust Center
  slug: atarim-io-trust-center
  summary_line: SOC 2, GDPR
slug: atarim-io
tags:
- Company
- AI Agents
- MCP
- WordPress
- Web Agencies
- Client Feedback
- Webhook
- Website Management
website: https://atarim.io/
---
