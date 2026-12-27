---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 169
  human_in_the_loop: 1
  name: White Label Loyalty Agentic Access
  operation_count: 304
  slug: white-label-loyalty-agentic-access
  summary_line: 304 operations · 169 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rewards.wlloyalty.net/v1
  baseurl_source: declared
  description: The Rewards API (WLL Rewards Core API) powers earning, rewards, vouchers and member management for a loyalty programme - customer events, points and wallets, the reward catalog, redemptions, tiers, ba
  name: White Label Loyalty Rewards API
  slug: white-label-loyalty-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/white-label-loyalty/rate-limits/white-label-loyalty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/white-label-loyalty-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/conventions/white-label-loyalty-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/white-label-loyalty-conventions.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/conventions/white-label-loyalty-conventions.yml
  title: ''
  type: Conventions
  url: conventions/white-label-loyalty-conventions.yml
- group: auth
  href: https://artifacts.apis.io/white-label-loyalty/scopes/white-label-loyalty-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/white-label-loyalty-scopes.yml
- group: build
  href: https://artifacts.apis.io/white-label-loyalty/mcp/white-label-loyalty-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/white-label-loyalty-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/mcp/white-label-loyalty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/white-label-loyalty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/agentic-access/white-label-loyalty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/white-label-loyalty-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/rules/white-label-loyalty-rules.yml
  title: ''
  type: Spectral
  url: rules/white-label-loyalty-rules.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/json-ld/white-label-loyalty-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/white-label-loyalty-context.jsonld
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/vocabulary/white-label-loyalty-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/white-label-loyalty-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/data-model/white-label-loyalty-data-model.yml
  title: ''
  type: DataModel
  url: data-model/white-label-loyalty-data-model.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/errors/white-label-loyalty-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/white-label-loyalty-problem-types.yml
- group: design
  href: https://artifacts.apis.io/white-label-loyalty/conformance/white-label-loyalty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/white-label-loyalty-conformance.yml
- group: auth
  href: https://artifacts.apis.io/white-label-loyalty/authentication/white-label-loyalty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/white-label-loyalty-authentication.yml
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/llms/white-label-loyalty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/white-label-loyalty-llms.txt
- group: agent
  href: https://artifacts.apis.io/white-label-loyalty/well-known/white-label-loyalty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/white-label-loyalty-well-known.yml
- group: other
  href: https://artifacts.apis.io/white-label-loyalty/hosts/white-label-loyalty-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/white-label-loyalty-hosts.yml
- group: other
  href: https://artifacts.apis.io/white-label-loyalty/vendors/white-label-loyalty-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/white-label-loyalty-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whitelabel-loyalty.com/terms/
- group: build
  title: ''
  type: SDKs
  url: https://whitelabel-loyalty.com/technologies/customer-interface/sdk/
- group: commercial
  title: ''
  type: Pricing
  url: https://whitelabel-loyalty.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://whitelabel-loyalty.com/industries/media
- group: start
  title: ''
  type: GettingStarted
  url: https://kbase.whitelabel-loyalty.com/product/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whitelabel-loyalty.com/solutions/role/developer/
- group: company
  title: ''
  type: Blog
  url: https://whitelabel-loyalty.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WhiteLabel-Loyalty
- group: auth
  href: https://artifacts.apis.io/white-label-loyalty/security/white-label-loyalty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/white-label-loyalty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whitelabel-loyalty.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whitelabel-loyalty.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.whitelabel-loyalty.com/
created: '2026-12-14'
description: White Label Loyalty provides an enterprise-grade loyalty platform that enables businesses to design, launch, and manage customizable loyalty programmes. Their APIs let developers integrate points, rewards, and tiered benefits into web and mobile applications, supporting features such as real‑time balance queries, campaign management, and analytics. Trusted by major brands, the service focuses on scalability, security, and flexible branding to drive customer retention and revenue growth.
image: https://whitelabel-loyalty.com/og-default.png
json_schemas:
- name: CampaignDefinition
  property_count: 6
  slug: white-label-loyalty-campaign-definition
- name: CardIssuancePayload
  property_count: 8
  slug: white-label-loyalty-card-issuance-payload
- name: RewardDefinition
  property_count: 51
  slug: white-label-loyalty-reward-definition
- name: RewardPatch
  property_count: 47
  slug: white-label-loyalty-reward-patch
- name: TokenProfilePayload
  property_count: 14
  slug: white-label-loyalty-token-profile-payload
- name: UserDefinition
  property_count: 11
  slug: white-label-loyalty-user-definition
jsonld:
- class_count: 120
  name: White Label Loyalty Context
  property_count: 380
  slug: white-label-loyalty-context
layout: provider
mcp_servers:
- description: GitBook-hosted documentation MCP server for the White Label Loyalty Product Docs, advertised by the provider server card. It searches and reads documentation; it does not call the Rewards API.
  name: White Label Loyalty Product Docs MCP Server
  slug: white-label-loyalty-product-docs-mcp-server
modified: '2026-12-21'
name: White Label Loyalty
nav: Providers
network: true
overview: 'White Label Loyalty publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rewards API. Tagged areas include Company, Loyalty, Enterprise, and Platform.


  The White Label Loyalty catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  White Label Loyalty''s developer surface includes authentication, pricing, getting-started guide, engineering blog, documentation, API reference, and 25 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 1
  name: White Label Loyalty Rate Limits
  slug: white-label-loyalty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: White Label Loyalty API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 12
  slug: white-label-loyalty-rules
scopes:
- name: White Label Loyalty Scopes
  scope_count: 69
  slug: white-label-loyalty-scopes
  summary_line: 69 scopes
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 44.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.52
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.8
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.5
    developer_ergonomics: 59.9
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: White Label Loyalty Authentication
  slug: white-label-loyalty-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: White Label Loyalty Domain Security
  slug: white-label-loyalty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: earn-and-redeem
  slug: white-label-loyalty-earn-and-redeem
  url: https://artifacts.apis.io/white-label-loyalty/skills/white-label-loyalty-earn-and-redeem.md
- name: voucher-hold
  slug: white-label-loyalty-voucher-hold
  url: https://artifacts.apis.io/white-label-loyalty/skills/white-label-loyalty-voucher-hold.md
slug: white-label-loyalty
tags:
- Company
- Loyalty
- Enterprise
- Platform
website: https://whitelabel-loyalty.com
---
