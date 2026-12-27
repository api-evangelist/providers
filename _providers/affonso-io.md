---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 1
  name: Affonso Agentic Access
  operation_count: 146
  slug: affonso-io-agentic-access
  summary_line: 146 operations · 82 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Affonso's hosted Model Context Protocol server, served over Streamable HTTP at api.affonso.io/mcp, exposes tools for affiliates, fraud events, referrals, commissions, payouts, billing, Affiliate Finde
  name: Affonso MCP Server
  slug: affonso-mcp
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Search for affiliate opportunities and manage the team shortlist. Requires Finder API-key scopes.
  name: Affonso Affiliate Finder API
  slug: affonso-io-affiliate-finder-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage affiliate users and their partnerships
  name: Affonso Affiliates API
  slug: affonso-io-affiliates-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Read Affonso invoices for your team
  name: Affonso Billing API
  slug: affonso-io-billing-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Track affiliate click events
  name: Affonso Clicks API
  slug: affonso-io-clicks-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage commission transactions
  name: Affonso Commissions API
  slug: affonso-io-commissions-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Track server-side conversions with automatic commission calculation
  name: Affonso Conversions API
  slug: affonso-io-conversions-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage affiliate promotional coupons and discount codes
  name: Affonso Coupons API
  slug: affonso-io-coupons-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Discovery Agent setup wizard, lookalike URLs after create, continue-state reads, review memory, and match review. The agent searches on its own and delivers new matches regularly. Only delivered match
  name: Affonso Discovery API
  slug: affonso-io-discovery-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Embedded referral dashboard for in-app integration
  name: Affonso Embed API
  slug: affonso-io-embed-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Ingest generic S2S milestone events and lifecycle updates
  name: Affonso Events API
  slug: affonso-io-events-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: List Risk Center fraud events and confirm or resolve them (single or bulk by ID)
  name: Affonso Fraud Events API
  slug: affonso-io-fraud-events-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Browse public affiliate programs and active campaign teasers. Campaign briefs stay behind an approved partnership. Join is portal-only.
  name: Affonso Marketplace API
  slug: affonso-io-marketplace-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage the custom onboarding form, its questions, and per-affiliate answers + completion
  name: Affonso Onboarding API
  slug: affonso-io-onboarding-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage affiliate payouts
  name: Affonso Payouts API
  slug: affonso-io-payouts-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage affiliate program configuration, groups, creatives, and settings
  name: Affonso Program Settings API
  slug: affonso-io-program-settings-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage program-wide, group, and product promotion destinations
  name: Affonso Promotion URLs API
  slug: affonso-io-promotion-urls-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Track and manage referrals (leads and conversions)
  name: Affonso Referrals API
  slug: affonso-io-referrals-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Record lead signups (server-side equivalent of pixel.js)
  name: Affonso Signups API
  slug: affonso-io-signups-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Source-specific inbound adapters that normalize into canonical S2S events
  name: Affonso Sources API
  slug: affonso-io-sources-api
- baseURL: https://api.affonso.io/v1
  baseurl_source: declared
  description: Manage program-scoped affiliate tags and assignments
  name: Affonso Tags API
  slug: affonso-io-tags-api
artifact_total: 40
asyncapis:
- description: ''
  name: Affonso Io Webhooks Catalog
  slug: affonso-io-webhooks-catalog
common:
- group: auth
  href: https://artifacts.apis.io/affonso-io/scopes/affonso-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/affonso-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/affonso-io/agentic-access/affonso-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/affonso-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/affonso-io/rate-limits/affonso-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affonso-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/affonso-io/plans/affonso-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affonso-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/rules/affonso-io-rules.yml
  title: ''
  type: Spectral
  url: rules/affonso-io-rules.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/json-ld/affonso-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/affonso-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/affonso-io/vocabulary/affonso-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/affonso-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/affonso-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/asyncapi/affonso-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/affonso-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/data-model/affonso-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/affonso-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/components/affonso-io-components.yml
  title: ''
  type: Components
  url: components/affonso-io-components.yml
- group: build
  href: https://artifacts.apis.io/affonso-io/cli/affonso-io-cli.yml
  title: ''
  type: CLI
  url: cli/affonso-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/affonso-io/changelog/affonso-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/affonso-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/conventions/affonso-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/affonso-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/conventions/affonso-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/affonso-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/affonso-io/sandbox/affonso-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/affonso-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/lifecycle/affonso-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/affonso-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/errors/affonso-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/affonso-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/errors/affonso-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/affonso-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/affonso-io/conformance/affonso-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affonso-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/affonso-io/llms/affonso-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affonso-io-llms.txt
- group: other
  href: https://artifacts.apis.io/affonso-io/a2a/affonso-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/affonso-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/affonso-io/mcp/affonso-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/affonso-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/affonso-io/mcp/affonso-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/affonso-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/affonso-io/well-known/affonso-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/affonso-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/affonso-io/hosts/affonso-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/affonso-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/affonso-io/integrations/affonso-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/affonso-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/affonso-io/vendors/affonso-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/affonso-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/affonso-io/packages/affonso-io-packages.yml
  title: ''
  type: Packages
  url: packages/affonso-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://affonso.io/glossary/webhook
- group: build
  title: ''
  type: SDKs
  url: https://affonso.io/integrations/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.affonso.io\
- group: auth
  href: https://artifacts.apis.io/affonso-io/authentication/affonso-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/affonso-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/affonso-io/security/affonso-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affonso-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affonso.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.affonso.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.affonso.io/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://affonso.io/help/getting-started/overview
- group: operate
  title: ''
  type: Support
  url: https://affonso.io/help
- group: company
  title: ''
  type: Blog
  url: https://affonso.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://affonso.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://affonso.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://affonso.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://affonso.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://affonso.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://affonso.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://affonso.io/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://affonso.io/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://affonso.io/dpa
created: '2026-12-24'
description: 'Affonso is a partner growth and affiliate marketing platform for software companies: it helps SaaS teams find relevant partners, give them ways to promote, track clicks, signups and conversions, calculate commissions and manage affiliate payouts. Its REST API, TypeScript SDK, CLI and remote MCP server let developers and AI agents manage affiliates, referrals, commissions, payouts, coupons, program settings, marketplace listings and Discovery Agent prospecting.'
image: https://files.affonso.io/assets/affonso_og_image.png
json_schemas:
- name: CreateAffiliateInput
  property_count: 11
  slug: affonso-io-create-affiliate-input
- name: CreateConversionInput
  property_count: 23
  slug: affonso-io-create-conversion-input
- name: CreateEventInput
  property_count: 21
  slug: affonso-io-create-event-input
- name: SegmentTrackInput
  property_count: 8
  slug: affonso-io-segment-track-input
- name: TrackRequestInput
  property_count: 34
  slug: affonso-io-track-request-input
- name: UpdateAffiliateInput
  property_count: 12
  slug: affonso-io-update-affiliate-input
jsonld:
- class_count: 120
  name: Affonso Io Context
  property_count: 358
  slug: affonso-io-context
layout: provider
mcp_servers:
- description: Hosted Affonso MCP server (Streamable HTTP) exposing affiliate-program tools to AI assistants.
  name: Affonso MCP Server
  slug: affonso-mcp-server
modified: '2026-12-24'
name: Affonso
nav: Providers
network: true
overview: 'Affonso publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Affiliate Finder API, Affiliates API, Billing API, and 18 more. Tagged areas include Company, Affiliate Marketing, Partner Programs, Referrals, and Commissions.


  The Affonso catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Affonso''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 42 more developer resources.'
plans:
- name: Affonso Plans Pricing
  plan_count: 5
  slug: affonso-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 8
  name: Affonso Rate Limits
  slug: affonso-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Affonso API Rules
  rule_count: 67
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 13
  slug: affonso-io-rules
scopes:
- name: Affonso Scopes
  scope_count: 29
  slug: affonso-io-scopes
  summary_line: 29 scopes
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.94
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Affonso Authentication
  slug: affonso-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Affonso Domain Security
  slug: affonso-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: affonso-affiliate-approval
  slug: affonso-io-affiliate-approval
  url: https://artifacts.apis.io/affonso-io/skills/affonso-io-affiliate-approval.md
- name: affonso-payout-processing
  slug: affonso-io-payout-processing
  url: https://artifacts.apis.io/affonso-io/skills/affonso-io-payout-processing.md
- name: affonso-server-side-conversion-tracking
  slug: affonso-io-server-side-conversion-tracking
  url: https://artifacts.apis.io/affonso-io/skills/affonso-io-server-side-conversion-tracking.md
slug: affonso-io
tags:
- Company
- Affiliate Marketing
- Partner Programs
- Referrals
- Commissions
- Payouts
- Software-as-a-Service
- MCP
website: https://affonso.io/
---
