---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SaaS RFP Agentic Access
  operation_count: 14
  slug: saasrfp-com-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Bids API from SaaS RFP — 1 operation(s) for bids.
  name: SaaS RFP Bids API
  slug: saasrfp-com-bids-api
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Me API from SaaS RFP — 1 operation(s) for me.
  name: SaaS RFP Me API
  slug: saasrfp-com-me-api
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Products API from SaaS RFP — 2 operation(s) for products.
  name: SaaS RFP Products API
  slug: saasrfp-com-products-api
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Rfps API from SaaS RFP — 3 operation(s) for rfps.
  name: SaaS RFP Rfps API
  slug: saasrfp-com-rfps-api
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Search API from SaaS RFP — 1 operation(s) for search.
  name: SaaS RFP Search API
  slug: saasrfp-com-search-api
- baseURL: https://saasrfp.com
  baseurl_source: declared
  description: The Vendors API from SaaS RFP — 2 operation(s) for vendors.
  name: SaaS RFP Vendors API
  slug: saasrfp-com-vendors-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/saasrfp-com/capabilities/saasrfp-com-capability-edges.yml
  title: SaaS RFP Business Capability Map
  type: CapabilityMap
  url: capabilities/saasrfp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/saasrfp-com/agentic-access/saasrfp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saasrfp-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/saasrfp-com/rules/saasrfp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/saasrfp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/saasrfp-com/json-ld/saasrfp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saasrfp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/saasrfp-com/vocabulary/saasrfp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saasrfp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saasrfp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saasrfp-com/data-model/saasrfp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saasrfp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/saasrfp-com/errors/saasrfp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saasrfp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saasrfp-com/conformance/saasrfp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saasrfp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/saasrfp-com/llms/saasrfp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saasrfp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/saasrfp-com/well-known/saasrfp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saasrfp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saasrfp-com/hosts/saasrfp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saasrfp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saasrfp-com/vendors/saasrfp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saasrfp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saasrfp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saasrfp.com/privacy
- group: start
  title: ''
  type: Login
  url: https://saasrfp.com/login
- group: company
  title: ''
  type: Blog
  url: https://saasrfp.com/blog
- group: auth
  href: https://artifacts.apis.io/saasrfp-com/scopes/saasrfp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/saasrfp-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/saasrfp-com/authentication/saasrfp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saasrfp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/saasrfp-com/security/saasrfp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saasrfp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saasrfp.com/
created: '2026-11-23'
description: SaaS RFP provides a transparent marketplace where buyers can publicly post the software they pay for, including detailed feature usage and pricing. Sellers respond with competitive bids, fostering open price comparison and informed procurement decisions. The platform aims to increase market efficiency, reduce negotiation friction, and give visibility into software spend across industries. By making RFPs and bids public, SaaS RFP promotes fairness and data-driven purchasing for enterprises of all sizes.
image: https://saasrfp.com/opengraph-image?3c4c996454947157
json_schemas:
- name: Bid
  property_count: 16
  slug: saasrfp-com-bid
- name: CreateProductInput
  property_count: 9
  slug: saasrfp-com-create-product-input
- name: PostRfpsResult
  property_count: 4
  slug: saasrfp-com-post-rfps-result
- name: Product
  property_count: 14
  slug: saasrfp-com-product
- name: Rfp
  property_count: 19
  slug: saasrfp-com-rfp
- name: SubmitBidInput
  property_count: 8
  slug: saasrfp-com-submit-bid-input
jsonld:
- class_count: 21
  name: Saasrfp Com Context
  property_count: 63
  slug: saasrfp-com-context
layout: provider
modified: '2026-11-23'
name: SaaS RFP
nav: Providers
network: true
overview: 'SaaS RFP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bids API, Me API, Products API, and 3 more. Tagged areas include Software-as-a-Service, Marketplace, Procurement, Pricing, and B2B.


  The SaaS RFP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SaaS RFP''s developer surface includes engineering blog, authentication, and 19 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SaaS RFP API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: saasrfp-com-rules
scopes:
- name: SaaS RFP Scopes
  scope_count: 2
  slug: saasrfp-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 39.9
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
    base: 38.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 15.7
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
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
security:
- kind: authentication
  name: SaaS RFP Authentication
  slug: saasrfp-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SaaS RFP Domain Security
  slug: saasrfp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: saasrfp-com-submit-bid
  slug: saasrfp-com-submit-bid
  url: https://artifacts.apis.io/saasrfp-com/skills/saasrfp-com-submit-bid.md
slug: saasrfp-com
tags:
- Software-as-a-Service
- Marketplace
- Procurement
- Pricing
- B2B
website: https://saasrfp.com/
---
