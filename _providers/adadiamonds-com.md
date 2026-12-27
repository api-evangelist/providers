---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 78.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Ada Diamonds Agentic Access
  operation_count: 41
  slug: adadiamonds-com-agentic-access
  summary_line: 41 operations · 16 acting
api_count: 1
apis:
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: The Agentic checkout (ACP) API from Ada Diamonds — 4 operation(s) for agentic checkout (acp).
  name: Ada Diamonds Agentic checkout (ACP) API
  slug: adadiamonds-com-agentic-checkout-acp-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: The Agentic checkout (hosted link) API from Ada Diamonds — 1 operation(s) for agentic checkout (hosted link).
  name: Ada Diamonds Agentic checkout (hosted link) API
  slug: adadiamonds-com-agentic-checkout-hosted-link-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: The Agentic checkout (UCP) API from Ada Diamonds — 4 operation(s) for agentic checkout (ucp).
  name: Ada Diamonds Agentic checkout (UCP) API
  slug: adadiamonds-com-agentic-checkout-ucp-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Agentic commerce discovery API from Ada Diamonds — 3 operation(s) for agentic commerce discovery.
  name: Ada Diamonds Agentic commerce discovery API
  slug: adadiamonds-com-agentic-commerce-discovery-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: Consultation requests.
  name: Ada Diamonds Appointments API
  slug: adadiamonds-com-appointments-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: Batched reads and asynchronous catalog exports.
  name: Ada Diamonds Bulk API
  slug: adadiamonds-com-bulk-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  conformant_ops: 4
  description: Diamonds, engagement rings, and jewelry.
  name: Ada Diamonds Catalog API
  slug: adadiamonds-com-catalog-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  conformant_ops: 3
  description: Published guides and company information.
  name: Ada Diamonds Content API
  slug: adadiamonds-com-content-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  conformant_ops: 4
  description: API roots and credential checks.
  name: Ada Diamonds Discovery API
  slug: adadiamonds-com-discovery-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: The MCP API from Ada Diamonds — 1 operation(s) for mcp.
  name: Ada Diamonds MCP API
  slug: adadiamonds-com-mcp-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  conformant_ops: 1
  description: Self-serve credentials.
  name: Ada Diamonds Onboarding API
  slug: adadiamonds-com-onboarding-api
- baseURL: https://www.adadiamonds.com
  baseurl_source: declared
  description: The Search API from Ada Diamonds — 1 operation(s) for search.
  name: Ada Diamonds Search API
  slug: adadiamonds-com-search-api
artifact_total: 48
asyncapis:
- description: ''
  name: Adadiamonds Com Webhooks
  slug: adadiamonds-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/capabilities/adadiamonds-com-capability-edges.yml
  title: Ada Diamonds Business Capability Map
  type: CapabilityMap
  url: capabilities/adadiamonds-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adadiamonds-com/agentic-access/adadiamonds-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adadiamonds-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adadiamonds-com/plans/adadiamonds-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adadiamonds-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/rules/adadiamonds-com-rules.yml
  title: ''
  type: Spectral
  url: rules/adadiamonds-com-rules.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/json-ld/adadiamonds-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adadiamonds-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/vocabulary/adadiamonds-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adadiamonds-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adadiamonds-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/asyncapi/adadiamonds-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adadiamonds-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/data-model/adadiamonds-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adadiamonds-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/adadiamonds-com/cli/adadiamonds-com-cli.yml
  title: ''
  type: CLI
  url: cli/adadiamonds-com-cli.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/conventions/adadiamonds-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adadiamonds-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/conventions/adadiamonds-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adadiamonds-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adadiamonds-com/authentication/adadiamonds-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adadiamonds-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/errors/adadiamonds-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adadiamonds-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adadiamonds-com/conformance/adadiamonds-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adadiamonds-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adadiamonds-com/llms/adadiamonds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adadiamonds-com-llms.txt
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/a2a/adadiamonds-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adadiamonds-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/adadiamonds-com/mcp/adadiamonds-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adadiamonds-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adadiamonds-com/well-known/adadiamonds-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adadiamonds-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/hosts/adadiamonds-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adadiamonds-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/vendors/adadiamonds-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adadiamonds-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/adadiamonds-com/packages/adadiamonds-com-packages.yml
  title: ''
  type: SDKs
  url: packages/adadiamonds-com-packages.yml
- group: build
  href: https://artifacts.apis.io/adadiamonds-com/packages/adadiamonds-com-packages.yml
  title: ''
  type: Packages
  url: packages/adadiamonds-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adadiamonds.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://www.adadiamonds.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adadiamonds.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adadiamonds.com/pricing.md
- group: company
  title: ''
  type: Newsroom
  url: https://www.adadiamonds.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://www.adadiamonds.com/developers
- group: auth
  href: https://artifacts.apis.io/adadiamonds-com/scopes/adadiamonds-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adadiamonds-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/adadiamonds-com/security/adadiamonds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adadiamonds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adadiamonds.com/
- group: commercial
  href: https://artifacts.apis.io/adadiamonds-com/terms/adadiamonds-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adadiamonds-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/privacy/adadiamonds-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adadiamonds-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adadiamonds-com/eligibility/adadiamonds-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adadiamonds-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adadiamonds-com/data-license/adadiamonds-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adadiamonds-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://adadiamonds.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.adadiamonds.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Ada Diamonds is a New York‑based jeweler specializing in lab‑grown diamond engagement rings and fine jewelry. The company offers custom‑made pieces crafted with premium lab diamonds curated by experts, providing high quality at accessible prices. Their online store showcases a wide selection of settings, styles, and metal options, catering to customers seeking sustainable and ethically sourced gemstones for special occasions.
finops:
- has_sources: true
  method: derived
  name: Ada Diamonds Finops
  primary_unit: ''
  service_category: ''
  slug: adadiamonds-com-finops
  template: true
image: https://www.adadiamonds.com/api/og/?title=Lab%20Diamond%20Engagement%20%26%20Wedding%20Rings
json_schemas:
- name: AcpCheckoutSession
  property_count: 18
  slug: adadiamonds-com-acp-checkout-session
- name: AcpFeedProduct
  property_count: 27
  slug: adadiamonds-com-acp-feed-product
- name: ApiIndex
  property_count: 11
  slug: adadiamonds-com-api-index
- name: ApiKeyRequest
  property_count: 4
  slug: adadiamonds-com-api-key-request
- name: ApiKey
  property_count: 8
  slug: adadiamonds-com-api-key
- name: ArticleList
  property_count: 3
  slug: adadiamonds-com-article-list
- name: Article
  property_count: 9
  slug: adadiamonds-com-article
- name: CheckoutLink
  property_count: 11
  slug: adadiamonds-com-checkout-link
- name: ConsultationRequest
  property_count: 7
  slug: adadiamonds-com-consultation-request
- name: ConsultationResponse
  property_count: 7
  slug: adadiamonds-com-consultation-response
- name: DiamondList
  property_count: 4
  slug: adadiamonds-com-diamond-list
- name: Diamond
  property_count: 15
  slug: adadiamonds-com-diamond
- name: EngagementRingList
  property_count: 5
  slug: adadiamonds-com-engagement-ring-list
- name: EngagementRing
  property_count: 13
  slug: adadiamonds-com-engagement-ring
- name: JewelryItem
  property_count: 12
  slug: adadiamonds-com-jewelry-item
- name: JewelryList
  property_count: 4
  slug: adadiamonds-com-jewelry-list
- name: Job
  property_count: 12
  slug: adadiamonds-com-job
- name: RegistrationDescription
  property_count: 5
  slug: adadiamonds-com-registration-description
- name: ShowroomList
  property_count: 3
  slug: adadiamonds-com-showroom-list
- name: UcpCheckoutRequest
  property_count: 4
  slug: adadiamonds-com-ucp-checkout-request
- name: UcpCheckout
  property_count: 14
  slug: adadiamonds-com-ucp-checkout
jsonld:
- class_count: 62
  name: Adadiamonds Com Context
  property_count: 209
  slug: adadiamonds-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.adadiamonds.com.
  name: Ada Diamonds MCP Server
  slug: adadiamonds-com-mcp-yml
modified: '2026-10-31'
name: Ada Diamonds
nav: Providers
network: true
overview: 'Ada Diamonds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agentic checkout (ACP) API, Agentic checkout (hosted link) API, Agentic checkout (UCP) API, and 9 more. Tagged areas include Jewelry, Lab Diamonds, Engagement Rings, New York, and E-Commerce.


  The Ada Diamonds catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ada Diamonds'' developer surface includes CLI, authentication, sandbox, pricing, API reference, and 33 more developer resources.'
plans:
- name: Ada Diamonds Plans Pricing
  plan_count: 1
  slug: adadiamonds-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Ada Diamonds API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 1
  slug: adadiamonds-com-rules
scopes:
- name: Ada Diamonds Scopes
  scope_count: 6
  slug: adadiamonds-com-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 43.6
    discoverability: 86.7
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adadiamonds-com/adadiamonds-com-2026-12-08T090958.png
security:
- kind: authentication
  name: Ada Diamonds Authentication
  slug: adadiamonds-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ada Diamonds Domain Security
  slug: adadiamonds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: adadiamonds-com-acp-checkout
  slug: adadiamonds-com-acp-checkout
  url: https://artifacts.apis.io/adadiamonds-com/skills/adadiamonds-com-acp-checkout.md
- name: adadiamonds-com-bulk-export-catalog
  slug: adadiamonds-com-bulk-export-catalog
  url: https://artifacts.apis.io/adadiamonds-com/skills/adadiamonds-com-bulk-export-catalog.md
- name: adadiamonds-com-onboarding
  slug: adadiamonds-com-onboarding
  url: https://artifacts.apis.io/adadiamonds-com/skills/adadiamonds-com-onboarding.md
- name: adadiamonds-com-search
  slug: adadiamonds-com-search
  url: https://artifacts.apis.io/adadiamonds-com/skills/adadiamonds-com-search.md
- name: adadiamonds-com-ucp-complete-purchase
  slug: adadiamonds-com-ucp-complete-purchase
  url: https://artifacts.apis.io/adadiamonds-com/skills/adadiamonds-com-ucp-complete-purchase.md
slug: adadiamonds-com
tags:
- Jewelry
- Lab Diamonds
- Engagement Rings
- New York
- E-Commerce
website: https://adadiamonds.com/
---
