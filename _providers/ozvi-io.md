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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Ozvi Agentic Access
  operation_count: 21
  slug: ozvi-io-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that every Ozvi board serves at /<board>/mcp, letting Claude, ChatGPT, Cursor or VS Code search feedback, find duplicates, file items, change statuses, merge duplic
  name: Ozvi MCP Server
  slug: ozvi-mcp-server
- description: 'Outgoing JSON webhooks signed per the Standard Webhooks specification (webhook-id, webhook-timestamp, webhook-signature HMAC-SHA256) for item creation, status changes, comments, merges, GitHub links, '
  name: Ozvi Webhooks
  slug: ozvi-webhooks
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: The token itself.
  name: Ozvi Account API
  slug: ozvi-io-account-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Tags and statuses.
  name: Ozvi Board API
  slug: ozvi-io-board-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Updates; publishing e-mails the voters of shipped ideas.
  name: Ozvi Changelog API
  slug: ozvi-io-changelog-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Public comments and the team's internal notes.
  name: Ozvi Comments API
  slug: ozvi-io-comments-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Webhooks and exports.
  name: Ozvi Integrations API
  slug: ozvi-io-integrations-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Ideas (public, voted) and bug reports (private to the reporter and the team).
  name: Ozvi Items API
  slug: ozvi-io-items-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Customers and team with your app's traits (team only).
  name: Ozvi People API
  slug: ozvi-io-people-api
- baseURL: https://ozvi.io/feedback/api/v1
  baseurl_source: declared
  description: Who wants an idea; votes on behalf of customers (team only).
  name: Ozvi Votes API
  slug: ozvi-io-votes-api
artifact_total: 30
asyncapis:
- description: ''
  name: Ozvi Io Webhooks
  slug: ozvi-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/ozvi-io/asyncapi/ozvi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ozvi-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ozvi-io/agentic-access/ozvi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ozvi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ozvi-io/rate-limits/ozvi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ozvi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ozvi-io/plans/ozvi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ozvi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/rules/ozvi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ozvi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/json-ld/ozvi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ozvi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ozvi-io/vocabulary/ozvi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ozvi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ozvi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/data-model/ozvi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ozvi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/components/ozvi-io-components.yml
  title: ''
  type: Components
  url: components/ozvi-io-components.yml
- group: operate
  href: https://artifacts.apis.io/ozvi-io/changelog/ozvi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ozvi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/conventions/ozvi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ozvi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/conventions/ozvi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ozvi-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/xzamiska/ozvi/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/ozvi-io/security/ozvi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ozvi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ozvi-io/scopes/ozvi-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ozvi-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/lifecycle/ozvi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ozvi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/errors/ozvi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ozvi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ozvi-io/conformance/ozvi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ozvi-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/ozvi-io/mcp/ozvi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ozvi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ozvi-io/mcp/ozvi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ozvi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ozvi-io/well-known/ozvi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ozvi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ozvi-io/hosts/ozvi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ozvi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ozvi-io/integrations/ozvi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ozvi-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ozvi-io/packages/ozvi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ozvi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ozvi-io/packages/ozvi-io-packages.yml
  title: ''
  type: Packages
  url: packages/ozvi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ozvi-io/authentication/ozvi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ozvi-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ozvi.io/
- group: auth
  href: https://artifacts.apis.io/ozvi-io/security/ozvi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozvi-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ozvi.io/docs/widget
- group: docs
  title: ''
  type: APIReference
  url: https://ozvi.io/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://ozvi.io/en#pricing
- group: company
  title: ''
  type: Blog
  url: https://ozvi.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://ozvi.io/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xzamiska
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/xzamiska/ozvi
- group: start
  title: ''
  type: SignUp
  url: https://ozvi.io/app/login?start=1&hl=sk
- group: operate
  title: ''
  type: Support
  url: mailto:support@ozvi.io
- group: operate
  title: ''
  type: Roadmap
  url: https://ozvi.io/feedback/ideas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ozvi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ozvi.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ozvi.io/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://ozvi.io/subprocessors
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://ozvi.io/accessibility
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ozvi.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ozvi.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ozvi.io/dpa
- group: other
  title: ''
  type: NoticeAndAction
  url: https://ozvi.io/terms
- group: other
  title: ''
  type: AITransparency
  url: https://ozvi.io/docs/api
- group: other
  title: ''
  type: ExitAssistance
  url: https://ozvi.io/en
created: '2026-12-25'
description: Ozvi is a source-available customer feedback service from Slovakia (operated by Zamiska solutions s.r.o.) that collects private bug reports with masked screenshots, public idea boards with voting, a roadmap and a changelog that e-mails voters when an idea ships. Each board exposes a REST API described by its own OpenAPI 3.1 document, a remote MCP server over Streamable HTTP with OAuth or personal tokens, Standard Webhooks deliveries, and an embeddable MIT-licensed widget, and the whole product can be self-hosted under the FSL.
image: https://ozvi.io/og/ozvi-sk.png
json_schemas:
- name: ItemDetail
  property_count: 5
  slug: ozvi-io-item-detail
- name: Item
  property_count: 21
  slug: ozvi-io-item
- name: Statuses
  property_count: 2
  slug: ozvi-io-statuses
- name: UpdateItemRequest
  property_count: 6
  slug: ozvi-io-update-item-request
- name: User
  property_count: 13
  slug: ozvi-io-user
- name: VoteResult
  property_count: 5
  slug: ozvi-io-vote-result
jsonld:
- class_count: 34
  name: Ozvi Io Context
  property_count: 91
  slug: ozvi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ozvi.io requiring OAuth; 17 tools listed.
  name: Ozvi MCP Server
  slug: ozvi-mcp-server
modified: '2026-12-25'
name: Ozvi
nav: Providers
network: true
overview: 'Ozvi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Board API, Changelog API, and 7 more. Tagged areas include Company, Customer Feedback, Bug Reporting, Feature Requests, and Product Roadmap.


  The Ozvi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ozvi''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, signup flow, and 43 more developer resources.'
plans:
- name: Ozvi Plans Pricing
  plan_count: 4
  slug: ozvi-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Ozvi Rate Limits
  slug: ozvi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ozvi API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 5
  slug: ozvi-io-rules
scopes:
- name: Ozvi Scopes
  scope_count: 3
  slug: ozvi-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 8.2
      facet: regulatory
      mean: 15.1
      score: 69.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.89
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 69.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ozvi Authentication
  slug: ozvi-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Ozvi Domain Security
  slug: ozvi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ozvi Vulnerability Disclosure
  slug: ozvi-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: file-feedback
  slug: ozvi-io-file-feedback
  url: https://artifacts.apis.io/ozvi-io/skills/ozvi-io-file-feedback.md
- name: publish-changelog
  slug: ozvi-io-publish-changelog
  url: https://artifacts.apis.io/ozvi-io/skills/ozvi-io-publish-changelog.md
- name: triage-feedback
  slug: ozvi-io-triage-feedback
  url: https://artifacts.apis.io/ozvi-io/skills/ozvi-io-triage-feedback.md
slug: ozvi-io
tags:
- Company
- Customer Feedback
- Bug Reporting
- Feature Requests
- Product Roadmap
- Changelog
- MCP
- Webhook
- Self-Hosted
website: https://ozvi.io/
---
