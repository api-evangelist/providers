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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 42.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.competitortracker.io
  baseurl_source: declared
  description: 'REST API for Competitor Tracker & Co.: competitors, detected changes, snapshots, labels, weekly brief, dispatches (email, Slack and webhook delivery), billing, API keys and organization management, do'
  name: Competitor Tracker & Co. API
  slug: competitortracker-io-api
- description: Remote streamable-HTTP MCP server documented at competitortracker.io/docs/mcp/ ("50 tools across 13 areas"), OAuth-protected via auth.competitortracker.io; anonymously, initialize returns serverInfo c
  name: Competitor Tracker & Co. MCP Server
  slug: competitortracker-io-mcp
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/competitortracker-io/rate-limits/competitortracker-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/competitortracker-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/competitortracker-io/plans/competitortracker-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/competitortracker-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/rules/competitortracker-io-rules.yml
  title: ''
  type: Spectral
  url: rules/competitortracker-io-rules.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/json-ld/competitortracker-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/competitortracker-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/competitortracker-io/vocabulary/competitortracker-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/competitortracker-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/competitortracker-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/data-model/competitortracker-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/competitortracker-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/conventions/competitortracker-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/competitortracker-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/competitortracker-io/authentication/competitortracker-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/competitortracker-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/competitortracker-io/scopes/competitortracker-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/competitortracker-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/competitortracker-io/lifecycle/competitortracker-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/competitortracker-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/lifecycle/competitortracker-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/competitortracker-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/errors/competitortracker-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/competitortracker-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/competitortracker-io/conformance/competitortracker-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/competitortracker-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/competitortracker-io/overlays/competitortracker-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/competitortracker-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/competitortracker-io/llms/competitortracker-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/competitortracker-io-llms.txt
- group: build
  href: https://artifacts.apis.io/competitortracker-io/mcp/competitortracker-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/competitortracker-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/competitortracker-io/mcp/competitortracker-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/competitortracker-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/competitortracker-io/well-known/competitortracker-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/competitortracker-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/competitortracker-io/hosts/competitortracker-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/competitortracker-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/competitortracker-io/integrations/competitortracker-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/competitortracker-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/competitortracker-io/vendors/competitortracker-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/competitortracker-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/competitortracker-io/security/competitortracker-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/competitortracker-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://competitortracker.io/
- group: docs
  title: ''
  type: Documentation
  url: https://competitortracker.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://competitortracker.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://competitortracker.io/docs/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://competitortracker.io/docs/authentication/
- group: commercial
  title: ''
  type: Pricing
  url: https://competitortracker.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://competitortracker.io/blog/
- group: company
  title: ''
  type: About
  url: https://competitortracker.io/about/
- group: start
  title: ''
  type: SignUp
  url: https://app.competitortracker.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://competitortracker.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://competitortracker.io/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://competitortracker.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/competitortracker-io/terms/competitortracker-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/competitortracker-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/competitortracker-io/privacy/competitortracker-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/competitortracker-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/competitortracker-io/eligibility/competitortracker-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/competitortracker-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/competitortracker-io/ai-preferences/competitortracker-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/competitortracker-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/competitortracker-io/data-license/competitortracker-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/competitortracker-io-data-license.yml
created: '2026-11-04'
description: Competitor Tracker & Co. (competitortracker.io), operated by CofounderGPT Inc., is a competitive-intelligence platform that detects changes on competitor websites (pricing, product, messaging and corporate pages), backfills months of history, classifies each change and delivers it as a weekly Monday dossier for humans, while exposing the same data to AI agents through a documented REST API and an MCP server. It sells coin packs (one coin follows one competitor for one month) rather than subscriptions, and publishes open competitive-intelligence data sets. It is not affiliated with CompetiTracker (competitracker.com) or CompetitorTrack (competitortrack.io).
image: https://competitortracker.io/img/og/cover-home-en_hu_7dde96b20eaeff63.jpg
json_schemas:
- name: GetV1CompetitorsResponse
  property_count: 2
  slug: competitortracker-io-get-v1-competitors-response
- name: GetV1OrgInvitesResponse
  property_count: 1
  slug: competitortracker-io-get-v1-org-invites-response
- name: GetV1OrgResponse
  property_count: 5
  slug: competitortracker-io-get-v1-org-response
- name: PatchV1OrgResponse
  property_count: 5
  slug: competitortracker-io-patch-v1-org-response
- name: PostV1ApiKeysRequest
  property_count: 3
  slug: competitortracker-io-post-v1-api-keys-request
- name: PostV1ApiKeysResponse
  property_count: 5
  slug: competitortracker-io-post-v1-api-keys-response
jsonld:
- class_count: 23
  name: Competitortracker Io Context
  property_count: 32
  slug: competitortracker-io-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server for Competitor Tracker & Co. Streamable HTTP at https://mcp.competitortracker.io/mcp; a thin facade that forwards each tool call to the REST API (one tool per API endpoint) '
  name: Competitor Tracker & Co. MCP Server
  slug: competitor-tracker-co-mcp-server
modified: '2026-11-04'
name: Competitor Tracker & Co.
nav: Providers
network: true
overview: 'Competitor Tracker & Co. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Competitive Intelligence, Competitor Tracking, Website Change Monitoring, and Price Monitoring.


  The Competitor Tracker & Co. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Competitor Tracker & Co.''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 33 more developer resources.'
plans:
- name: Competitor Tracker & Co. Plans Pricing
  plan_count: 5
  slug: competitortracker-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Competitor Tracker & Co. Rate Limits
  slug: competitortracker-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Competitor Tracker & Co. API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: competitortracker-io-rules
scopes:
- name: Competitor Tracker & Co. Scopes
  scope_count: 22
  slug: competitortracker-io-scopes
  summary_line: 22 scopes
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 44.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.26
  coverage:
    artifact_dirs: 34
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Competitor Tracker & Co. Authentication
  slug: competitortracker-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Competitor Tracker & Co. Domain Security
  slug: competitortracker-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: manage-api-keys
  slug: competitortracker-io-manage-api-keys
  url: https://artifacts.apis.io/competitortracker-io/skills/competitortracker-io-manage-api-keys.md
- name: manage-organization
  slug: competitortracker-io-manage-organization
  url: https://artifacts.apis.io/competitortracker-io/skills/competitortracker-io-manage-organization.md
- name: track-competitors
  slug: competitortracker-io-track-competitors
  url: https://artifacts.apis.io/competitortracker-io/skills/competitortracker-io-track-competitors.md
slug: competitortracker-io
tags:
- Company
- Competitive Intelligence
- Competitor Tracking
- Website Change Monitoring
- Price Monitoring
- Market Intelligence
- MCP
- AI Agents
website: https://competitortracker.io/
---
