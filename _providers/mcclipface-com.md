---
access_model:
  confidence: high
  label: Free, self-serve
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - authentication
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: McClipFace Agentic Access
  operation_count: 14
  slug: mcclipface-com-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- description: Hosted MCP server for AI assistants. It looks up prices, price history, deals and codes, discovers products, and records shopping results a shopper agreed to share. It needs no key or account.
  name: McClipFace MCP Server
  slug: mcclipface-com-mcp-server
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Looks up current coupon codes and deals for one store, or codes for a product across stores, with a ready-to-show answer and a shopping link for each offer. Needs a free, email-verified API key sent a
  name: McClipFace Coupons API
  slug: mcclipface-com-coupons-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Lists stores whose newest US coupon code was recently added to the catalogue, one event per store. No key is needed.
  name: McClipFace Activity API
  slug: mcclipface-com-activity-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Returns a current deal digest across stores, with an optional filter for a named store or brand. Needs a free, email-verified API key sent as a Bearer token.
  name: McClipFace Deals API
  slug: mcclipface-com-deals-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Builds a tracked link to a product or search page at a store, when the store affiliate program allows deep links. Needs a free, email-verified API key sent as a Bearer token.
  name: McClipFace Deeplink API
  slug: mcclipface-com-deeplink-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Finds deals that match interests, categories or keywords, without naming a store. No key is needed.
  name: McClipFace Discover API
  slug: mcclipface-com-discover-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Serves the McClipFace usage guide by section, as JSON or plain markdown. No key is needed.
  name: McClipFace Guide API
  slug: mcclipface-com-guide-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Reports anonymous usage estimates for the McClipFace operator. It needs an operator token that is not issued to developers.
  name: McClipFace Metrics API
  slug: mcclipface-com-metrics-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Records coupon results, offers found and problems, only after a shopper opts in to Community mode. Reports are anonymous. No key is needed.
  name: McClipFace Reports API
  slug: mcclipface-com-reports-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Returns one live code for a store, for use on a proof card. Needs a free, email-verified API key sent as a Bearer token.
  name: McClipFace Shop API
  slug: mcclipface-com-shop-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Returns public coverage counts for stores, codes and offers, with their definitions. No key is needed.
  name: McClipFace Stats API
  slug: mcclipface-com-stats-api
- baseURL: https://mcclipface.com
  baseurl_source: declared
  description: Returns the current McClipFace skill version and what changed in it. No key is needed.
  name: McClipFace Version API
  slug: mcclipface-com-version-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/mcclipface-com/overlays/mcclipface-com-coupons-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mcclipface-com-coupons-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/mcclipface-com/rate-limits/mcclipface-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mcclipface-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mcclipface-com/plans/mcclipface-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcclipface-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/json-ld/mcclipface-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcclipface-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcclipface-com/vocabulary/mcclipface-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcclipface-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/data-model/mcclipface-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcclipface-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mcclipface-com/changelog/mcclipface-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mcclipface-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/conventions/mcclipface-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mcclipface-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/conventions/mcclipface-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mcclipface-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/lifecycle/mcclipface-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mcclipface-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/errors/mcclipface-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcclipface-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/mcclipface-com/integrations/mcclipface-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mcclipface-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/mcclipface-com/authentication/mcclipface-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcclipface-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mcclipface-com/agentic-access/mcclipface-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcclipface-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mcclipface-com/rules/mcclipface-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcclipface-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/mcclipface-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://mcclipface.com/security.html
- group: design
  href: https://artifacts.apis.io/mcclipface-com/conformance/mcclipface-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcclipface-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcclipface-com/llms/mcclipface-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcclipface-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcclipface-com/mcp/mcclipface-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcclipface-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mcclipface-com/well-known/mcclipface-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcclipface-com-security.txt
- group: agent
  href: https://artifacts.apis.io/mcclipface-com/well-known/mcclipface-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcclipface-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcclipface-com/hosts/mcclipface-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mcclipface-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcclipface-com/vendors/mcclipface-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mcclipface-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcclipface.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://mcclipface.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcclipface.com/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://mcclipface.com/mcp/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcclipface.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://mcclipface.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mcclipface.com/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://mcclipface.com/developers
- group: auth
  href: https://artifacts.apis.io/mcclipface-com/security/mcclipface-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcclipface-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcclipface-com/security/mcclipface-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcclipface-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcclipface.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mcclipface.com/.well-known/agent-skills/index.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcclipface.com/developers
- group: start
  title: ''
  type: SignUp
  url: https://mcclipface.com/developers/keys
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mcclipface.com/privacy.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcclipface.com/changelog.html
created: '2026-11-18'
description: 'McClipFace is a free price-check and shopping service for AI assistants, operated by GetClippy LLC. It looks up prices, price history, deals and coupon codes for a known item, brand, store or product link, and suggests products for gifts and open-ended needs. Assistants connect to its hosted MCP server without a key or an account. Scripts and apps can use a small REST API: the coupon, deal, shop proof and deep link endpoints need a free, email-verified API key sent as a Bearer token, while the discovery, reporting and metadata endpoints are keyless. Some links are affiliate links that may earn McClipFace a commission.'
image: https://mcclipface.com/og-card.png?v=20261013b
json_schemas:
- name: CouponsResponse
  property_count: 0
  slug: mcclipface-com-coupons-response
- name: DealsResponse
  property_count: 15
  slug: mcclipface-com-deals-response
- name: DeepLinkResponse
  property_count: 13
  slug: mcclipface-com-deep-link-response
- name: OfferBatchResult
  property_count: 1
  slug: mcclipface-com-offer-batch-result
- name: RecentActivity
  property_count: 4
  slug: mcclipface-com-recent-activity
- name: ShopProof
  property_count: 3
  slug: mcclipface-com-shop-proof
- name: UsageMetrics
  property_count: 11
  slug: mcclipface-com-usage-metrics
jsonld:
- class_count: 16
  name: Mcclipface Com Context
  property_count: 95
  slug: mcclipface-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcclipface.com over streamable HTTP; 3 tools listed.
  name: McClipFace MCP Server
  slug: mcclipface
modified: '2026-12-24'
name: McClipFace
nav: Providers
network: true
overview: 'McClipFace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Coupons API, Activity API, Deals API, and 9 more. Tagged areas include Artificial Intelligence, Shopping, Coupons, Deals, and Price Comparison.


  The McClipFace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  McClipFace''s developer surface includes changelog, authentication, support, documentation, engineering blog, getting-started guide, API reference, and 33 more developer resources.'
plans:
- name: McClipFace Plans Pricing
  plan_count: 2
  slug: mcclipface-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: McClipFace Rate Limits
  slug: mcclipface-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: McClipFace API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: mcclipface-com-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.9
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 71.4
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcclipface-com/mcclipface-com-2026-12-08T230410.png
security:
- kind: authentication
  name: McClipFace Authentication
  slug: mcclipface-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: McClipFace Domain Security
  slug: mcclipface-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: McClipFace Vulnerability Disclosure
  slug: mcclipface-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: mcclipface-browse-deals-by-interest
  slug: mcclipface-com-browse-deals-by-interest
  url: https://artifacts.apis.io/mcclipface-com/skills/mcclipface-com-browse-deals-by-interest.md
- name: mcclipface-find-coupons-for-a-store
  slug: mcclipface-com-find-coupons-for-a-store
  url: https://artifacts.apis.io/mcclipface-com/skills/mcclipface-com-find-coupons-for-a-store.md
- name: mcclipface-report-a-coupon-result
  slug: mcclipface-com-report-a-coupon-result
  url: https://artifacts.apis.io/mcclipface-com/skills/mcclipface-com-report-a-coupon-result.md
slug: mcclipface-com
tags:
- Artificial Intelligence
- Shopping
- Coupons
- Deals
- Price Comparison
- Affiliates
- MCP
website: https://mcclipface.com/
---
