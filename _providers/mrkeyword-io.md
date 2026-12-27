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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MrKeyword Agentic Access
  operation_count: 20
  slug: mrkeyword-io-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- description: Hosted SEO MCP server over streamable HTTP for Claude, Cursor and other MCP clients, exposing one workspace's own Search Console, ranking and audit data through 27 documented tools (22 read, 5 action)
  name: MrKeyword MCP Server
  slug: mrkeyword-mcp-server
- baseURL: https://app.mrkeyword.io/api/v1
  baseurl_source: declared
  description: Plan, balance and the machine-readable price list.
  name: MrKeyword Account API
  slug: mrkeyword-io-account-api
- baseURL: https://app.mrkeyword.io/api/v1
  baseurl_source: declared
  description: Page-level backlinks and referring domains.
  name: MrKeyword Backlinks API
  slug: mrkeyword-io-backlinks-api
- baseURL: https://app.mrkeyword.io/api/v1
  baseurl_source: declared
  description: Authority, traffic, backlinks, pages, age and one-call overviews.
  name: MrKeyword Domains API
  slug: mrkeyword-io-domains-api
- baseURL: https://app.mrkeyword.io/api/v1
  baseurl_source: declared
  description: Volume, CPC, difficulty, intent, ideas and clustering.
  name: MrKeyword Keywords API
  slug: mrkeyword-io-keywords-api
- baseURL: https://app.mrkeyword.io/api/v1
  baseurl_source: declared
  description: Predicted results pages from the public page index.
  name: MrKeyword SERP API
  slug: mrkeyword-io-serp-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/mrkeyword-io/agentic-access/mrkeyword-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mrkeyword-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mrkeyword-io/rate-limits/mrkeyword-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mrkeyword-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mrkeyword-io/plans/mrkeyword-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mrkeyword-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/rules/mrkeyword-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mrkeyword-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/json-ld/mrkeyword-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mrkeyword-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/vocabulary/mrkeyword-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mrkeyword-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/data-model/mrkeyword-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mrkeyword-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mrkeyword-io/changelog/mrkeyword-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mrkeyword-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/conventions/mrkeyword-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mrkeyword-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mrkeyword-io/authentication/mrkeyword-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mrkeyword-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/mrkeyword-io/lifecycle/mrkeyword-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mrkeyword-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/lifecycle/mrkeyword-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mrkeyword-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/errors/mrkeyword-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mrkeyword-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mrkeyword-io/conformance/mrkeyword-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mrkeyword-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mrkeyword-io/overlays/mrkeyword-io-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mrkeyword-io-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mrkeyword-io/llms/mrkeyword-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrkeyword-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mrkeyword-io/mcp/mrkeyword-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mrkeyword-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mrkeyword-io/mcp/mrkeyword-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mrkeyword-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/mrkeyword-io/hosts/mrkeyword-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mrkeyword-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mrkeyword-io/integrations/mrkeyword-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mrkeyword-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mrkeyword-io/vendors/mrkeyword-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mrkeyword-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mrkeyword-io/security/mrkeyword-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mrkeyword-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mrkeyword-io/security/mrkeyword-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mrkeyword-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mrkeyword-io/security/mrkeyword-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrkeyword-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrkeyword.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mrkeyword.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mrkeyword.io/data-api
- group: build
  title: ''
  type: Postman
  url: https://mrkeyword.io/downloads/mrkeyword-postman-collection.json
- group: company
  title: ''
  type: Blog
  url: https://mrkeyword.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://mrkeyword.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://mrkeyword.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mrkeyword.io/app?auth=register
- group: start
  title: ''
  type: Login
  url: https://app.mrkeyword.io/
- group: operate
  title: ''
  type: Support
  url: https://mrkeyword.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://mrkeyword.io/faq
- group: company
  title: ''
  type: About
  url: https://mrkeyword.io/about
- group: auth
  title: ''
  type: Security
  url: https://mrkeyword.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mrkeyword.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mrkeyword.io/privacy
created: '2026-12-25'
description: MrKeyword is an AI SEO workspace built on first-party data -- a site owner's own Google Search Console and Bing Webmaster Tools properties, MrKeyword's own keyword database with live search volume, and its own crawler -- offering rank tracking, keyword research, site audits, backlink and domain authority data, and AI visibility tracking. It exposes an SEO data API, a Postman collection and an MCP server so AI assistants such as Claude and Cursor can read that data directly.
image: https://mrkeyword.io/og.png
json_schemas:
- name: Meta
  property_count: 5
  slug: mrkeyword-io-meta
jsonld:
- class_count: 2
  name: Mrkeyword Io Context
  property_count: 7
  slug: mrkeyword-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.mrkeyword.io over streamable HTTP requiring an API key; 27 tools listed.
  name: MrKeyword MCP Server
  slug: mrkeyword-mcp-server
modified: '2026-12-25'
name: MrKeyword
nav: Providers
network: true
overview: 'MrKeyword publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Backlinks API, Domains API, and 3 more. Tagged areas include Company, SEO, Keyword Research, Rank Tracking, and Site Audit.


  The MrKeyword catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MrKeyword''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: MrKeyword Plans Pricing
  plan_count: 4
  slug: mrkeyword-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: MrKeyword Rate Limits
  slug: mrkeyword-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: MrKeyword API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 6
  slug: mrkeyword-io-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.05
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 72.7
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 59.5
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
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MrKeyword Authentication
  slug: mrkeyword-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MrKeyword Domain Security
  slug: mrkeyword-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MrKeyword Vulnerability Disclosure
  slug: mrkeyword-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: MrKeyword Trust Center
  slug: mrkeyword-io-trust-center
  summary_line: trust center published
slug: mrkeyword-io
tags:
- Company
- SEO
- Keyword Research
- Rank Tracking
- Site Audit
- Backlinks
- MCP
- AI Agents
website: https://mrkeyword.io/
---
