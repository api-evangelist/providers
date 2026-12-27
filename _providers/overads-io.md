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
    error_semantics: documented
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: overads Agentic Access
  operation_count: 40
  slug: overads-io-agentic-access
  summary_line: 40 operations · 19 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.overads.io
  baseurl_source: declared
  description: MCP server (JSON-RPC 2.0) over the same data, the same key and the same per-workspace limits
  name: overads Public API MCP API
  slug: overads-io-public-api-mcp-api
- baseURL: https://api.overads.io
  baseurl_source: declared
  description: Versioned public REST API (sk_live_* key). Your own connected ad accounts and their metrics, plus our own landing-page crawl. Every response carries a provenance block naming the source and when it wa
  name: overads Public API V1 API
  slug: overads-io-public-api-v1-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/overads-io/agentic-access/overads-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overads-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/overads-io/rate-limits/overads-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overads-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overads-io/plans/overads-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overads-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overads-io/rules/overads-io-rules.yml
  title: ''
  type: Spectral
  url: rules/overads-io-rules.yml
- group: design
  href: https://artifacts.apis.io/overads-io/json-ld/overads-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/overads-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/overads-io/vocabulary/overads-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/overads-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/overads-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/overads-io/data-model/overads-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overads-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/overads-io/changelog/overads-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/overads-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/overads-io/conventions/overads-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/overads-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/overads-io/conventions/overads-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overads-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/overads-io/scopes/overads-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/overads-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/overads-io/lifecycle/overads-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overads-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overads-io/errors/overads-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overads-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overads-io/conformance/overads-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overads-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/overads-io/overlays/overads-io-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/overads-io-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/overads-io/llms/overads-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overads-io-llms.txt
- group: build
  href: https://artifacts.apis.io/overads-io/mcp/overads-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/overads-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/overads-io/mcp/overads-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overads-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/overads-io/well-known/overads-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overads-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/overads-io/hosts/overads-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overads-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/overads-io/integrations/overads-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/overads-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/overads-io/vendors/overads-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overads-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overads-io/authentication/overads-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overads-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/overads-io/security/overads-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overads-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overads.io/
- group: docs
  title: ''
  type: Documentation
  url: https://overads.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://overads.io/docs/api/posts
- group: start
  title: ''
  type: GettingStarted
  url: https://overads.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://overads.io/help
- group: company
  title: ''
  type: Blog
  url: https://overads.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://overads.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://overads.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://overads.io/status
- group: auth
  title: ''
  type: Security
  url: https://overads.io/legal/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://overads.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://overads.io/legal/privacy
- group: company
  title: ''
  type: About
  url: https://overads.io/about
- group: operate
  title: ''
  type: Contact
  url: https://overads.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/overads-io/
- group: other
  title: ''
  type: X
  url: https://x.com/overadsio
created: '2026-12-25'
description: overads (overads Inc.) is an AI marketing agent for small teams, in-house marketers, agencies, DTC operators and founders. Its agents draft and publish social media posts, monitor and manage paid ad accounts across Meta, Google Ads, LinkedIn and Snapchat, and write outbound sales follow-ups, with a human approval step before anything goes out. Developers can drive the platform through the overads REST API, webhooks and an MCP server.
image: https://overads.io/og-image.jpg
json_schemas:
- name: CreateConnectUrlDto
  property_count: 3
  slug: overads-io-create-connect-url-dto
- name: CreateManagedKeyDto
  property_count: 3
  slug: overads-io-create-managed-key-dto
- name: CreateWebhookDto
  property_count: 3
  slug: overads-io-create-webhook-dto
- name: PublicCreatePostDto
  property_count: 8
  slug: overads-io-public-create-post-dto
- name: PublicUpdatePostDto
  property_count: 8
  slug: overads-io-public-update-post-dto
- name: UpdateWebhookDto
  property_count: 4
  slug: overads-io-update-webhook-dto
jsonld:
- class_count: 9
  name: Overads Io Context
  property_count: 22
  slug: overads-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.overads.io requiring OAuth; 28 tools listed.
  name: overads MCP server
  slug: overads-mcp-server
modified: '2026-12-25'
name: overads
nav: Providers
network: true
overview: 'overads publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Public API MCP API and Public API V1 API. Tagged areas include Company, Marketing Automation, Social Media, Advertising, and AI Agents.


  The overads catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  overads'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: overads Plans Pricing
  plan_count: 2
  slug: overads-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: overads Rate Limits
  slug: overads-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: overads API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: overads-io-rules
scopes:
- name: overads Scopes
  scope_count: 8
  slug: overads-io-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 15.1
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.01
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 63.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: overads Authentication
  slug: overads-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: overads Domain Security
  slug: overads-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: manage-webhook-endpoints
  slug: overads-io-manage-webhook-endpoints
  url: https://artifacts.apis.io/overads-io/skills/overads-io-manage-webhook-endpoints.md
- name: monitor-ad-performance
  slug: overads-io-monitor-ad-performance
  url: https://artifacts.apis.io/overads-io/skills/overads-io-monitor-ad-performance.md
- name: publish-a-post-with-media
  slug: overads-io-publish-a-post-with-media
  url: https://artifacts.apis.io/overads-io/skills/overads-io-publish-a-post-with-media.md
- name: track-site-changes
  slug: overads-io-track-site-changes
  url: https://artifacts.apis.io/overads-io/skills/overads-io-track-site-changes.md
slug: overads-io
tags:
- Company
- Marketing Automation
- Social Media
- Advertising
- AI Agents
- Sales Outreach
- MCP
website: https://overads.io/
---
