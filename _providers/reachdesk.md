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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 54.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reachdesk operates a first-party remote Model Context Protocol server at https://app.reachdesk.com/mcp, on the same host as its REST API. It is a hosted HTTP endpoint an MCP client POSTs to directly —
  name: Reachdesk MCP Server
  slug: reachdesk-mcp
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Bulk Sends API from Reachdesk — 1 operation(s) for bulk sends.
  name: Reachdesk Bulk Sends API
  phrasing_intents:
  - id: bulk-create
    intent: Send a campaign gift to many recipients
    question: How do I send a gift from a campaign to a long list of recipients at once?
  phrasing_ops: 1
  slug: reachdesk-bulk-sends-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Campaigns API from Reachdesk — 1 operation(s) for campaigns.
  name: Reachdesk Campaigns API
  phrasing_intents:
  - id: trigger-campaign
    intent: Send a gift from a campaign
    question: How do I trigger a gift send from a campaign?
  phrasing_ops: 1
  slug: reachdesk-campaigns-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Contacts API from Reachdesk — 1 operation(s) for contacts.
  name: Reachdesk Contacts API
  phrasing_intents:
  - id: list-contacts
    intent: List organization contacts
    question: Who are the people in my organization?
  phrasing_ops: 1
  slug: reachdesk-contacts-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Gdpr API from Reachdesk — 2 operation(s) for gdpr.
  name: Reachdesk Gdpr API
  phrasing_intents:
  - id: create-gdpr-request
    intent: Submit a GDPR erasure or export request
    question: How do I request erasure of a subject's data under GDPR?
  - id: get-gdpr-request
    intent: Check a GDPR request's status
    question: Has my GDPR erasure request been processed yet?
  phrasing_ops: 2
  slug: reachdesk-gdpr-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Organization API from Reachdesk — 1 operation(s) for organization.
  name: Reachdesk Organization API
  phrasing_intents:
  - id: get-organization
    intent: Get my organization's details
    question: Which organization does my API token belong to?
  phrasing_ops: 1
  slug: reachdesk-organization-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Sends API from Reachdesk — 1 operation(s) for sends.
  name: Reachdesk Sends API
  phrasing_intents:
  - id: list-sends
    intent: List sent messages
    question: Which messages did my team send last month?
  - id: get-send
    intent: Get a sent message
    question: How do I look up one sent message?
  phrasing_ops: 2
  slug: reachdesk-sends-api
- baseURL: https://app.reachdesk.com/api/v2
  baseurl_source: declared
  description: The Transactions API from Reachdesk — 1 operation(s) for transactions.
  name: Reachdesk Transactions API
  phrasing_intents:
  - id: list-transactions
    intent: List credit transactions
    question: How do I see the credit balance transactions in my organization?
  phrasing_ops: 1
  slug: reachdesk-transactions-api
artifact_total: 25
asyncapis:
- description: ''
  name: Reachdesk Webhooks
  slug: reachdesk-webhooks
collections:
- collection_type: open
  name: Reachdesk API
  slug: open-reachdesk-api
common:
- group: other
  href: https://artifacts.apis.io/reachdesk/capabilities/reachdesk-capability-edges.yml
  title: Reachdesk Business Capability Map
  type: CapabilityMap
  url: capabilities/reachdesk-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/reachdesk/authentication/reachdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reachdesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reachdesk/security/reachdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachdesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reachdesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.reachdesk.com/hc/en-gb/categories/4404901379473-Integrations-API
- group: operate
  title: ''
  type: Support
  url: https://support.reachdesk.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.reachdesk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reachdesk.com/pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reachdesk
- group: other
  title: ''
  type: X
  url: https://x.com/ReachdeskHQ
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/reachdesk
- group: commercial
  href: https://artifacts.apis.io/reachdesk/plans/reachdesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reachdesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reachdesk/rate-limits/reachdesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reachdesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reachdesk/finops/reachdesk-finops.yml
  title: ''
  type: FinOps
  url: finops/reachdesk-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reachdesk.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://reachdesk.readme.io/reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://support.reachdesk.com/hc/en-gb/articles/29669486204305-Send-gifts-with-the-Reachdesk-Trigger-Campaign-API
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reachdesk.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reachdesk.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.reachdesk.com/users/sign_in
- group: agent
  href: https://artifacts.apis.io/reachdesk/well-known/reachdesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reachdesk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/reachdesk/mcp/reachdesk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reachdesk-mcp.yml
- group: build
  href: https://artifacts.apis.io/reachdesk/mcp/reachdesk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/reachdesk-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/reachdesk/scopes/reachdesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reachdesk-scopes.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/conventions/reachdesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reachdesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/errors/reachdesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reachdesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/data-model/reachdesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachdesk-data-model.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/lifecycle/reachdesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reachdesk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/reachdesk/changelog/reachdesk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reachdesk-changelog.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/conformance/reachdesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachdesk-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reachdesk/security/reachdesk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reachdesk-trust-center.yml
- group: design
  href: https://artifacts.apis.io/reachdesk/asyncapi/reachdesk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reachdesk-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/reachdesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/reachdesk/packages/reachdesk-packages.yml
  title: ''
  type: Packages
  url: packages/reachdesk-packages.yml
- group: agent
  href: https://artifacts.apis.io/reachdesk/llms/reachdesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reachdesk-llms.txt
- group: other
  href: https://artifacts.apis.io/reachdesk/overlays/reachdesk-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reachdesk-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/reachdesk/terms/reachdesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reachdesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reachdesk/privacy/reachdesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reachdesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reachdesk/compliance/reachdesk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reachdesk-compliance.yml
- group: other
  href: https://artifacts.apis.io/reachdesk/eligibility/reachdesk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reachdesk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reachdesk/ai-preferences/reachdesk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reachdesk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reachdesk/data-license/reachdesk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reachdesk-data-license.yml
created: '2026-06-13'
description: Reachdesk is a global B2B corporate gifting and direct mail platform that enables sales, marketing, and customer success teams to send physical gifts, branded merchandise, and digital rewards at scale. The Reachdesk REST API allows programmatic triggering of gift campaigns, integration with CRM and marketing automation tools, and management of sending workflows across 180+ countries. API tokens are generated via the platform settings and used to authenticate requests for campaign triggering and gift delivery operations.
finops:
- has_sources: true
  method: derived
  name: Reachdesk Finops
  primary_unit: order
  service_category: ''
  slug: reachdesk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reachdesk.png
jsonld:
- class_count: 10
  name: Reachdesk Context
  property_count: 24
  slug: reachdesk-context
layout: provider
mcp_servers:
- description: 'Reachdesk operates a first-party remote MCP server on its own API host. It is a hosted HTTP endpoint an MCP client POSTs to directly — there is no npx/stdio package to install. Access is OAuth 2.1: th'
  name: Reachdesk MCP Server
  slug: reachdesk
modified: '2026-08-13'
name: Reachdesk
nav: Providers
network: true
overview: 'Reachdesk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk Sends API, Campaigns API, Contacts API, and 5 more. Tagged areas include Corporate Gifting, Direct Mail, Swag, B2B, and Sales Enablement.


  The Reachdesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reachdesk''s developer surface includes authentication, documentation, support, engineering blog, pricing, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Reachdesk Plans Pricing
  plan_count: 5
  slug: reachdesk-plans-pricing
- name: Reachdesk Price Estimates
  plan_count: 0
  slug: reachdesk-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: Reachdesk Rate Limits
  slug: reachdesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Reachdesk API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: reachdesk-rules
scopes:
- name: Reachdesk Scopes
  scope_count: 2
  slug: reachdesk-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.4
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.5
    catalog_earned_first_party: 12.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 67.3
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 62.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reachdesk/reachdesk-2026-06-20T192631.png
security:
- kind: authentication
  name: Reachdesk Authentication
  slug: reachdesk-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Reachdesk Domain Security
  slug: reachdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reachdesk Trust Center
  slug: reachdesk-trust-center
  summary_line: verified, claimed, note
skill_count: 4
skills:
- name: reachdesk-bulk-send
  slug: reachdesk-bulk-send
  url: https://artifacts.apis.io/reachdesk/skills/reachdesk-bulk-send.md
- name: reachdesk-gdpr-request
  slug: reachdesk-gdpr-request
  url: https://artifacts.apis.io/reachdesk/skills/reachdesk-gdpr-request.md
- name: reachdesk-reconcile-spend
  slug: reachdesk-reconcile-spend
  url: https://artifacts.apis.io/reachdesk/skills/reachdesk-reconcile-spend.md
- name: reachdesk-send-a-gift
  slug: reachdesk-send-a-gift
  url: https://artifacts.apis.io/reachdesk/skills/reachdesk-send-a-gift.md
slug: reachdesk
tags:
- Corporate Gifting
- Direct Mail
- Swag
- B2B
- Sales Enablement
- Customer Success
- Marketing Automation
- Gifting Platform
- Rewards
- MCP
- AI Agents
- OpenAPI
website: https://www.reachdesk.com/
---
