---
access_model:
  confidence: medium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LemMeBuyIt Agentic Access
  operation_count: 30
  slug: lemmebuyit-com-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: https://api.lemmebuyit.com/v1
  baseurl_source: declared
  description: Immutable, replayable retail-events feed (Enterprise only).
  name: LemMeBuyIt Changes API
  slug: lemmebuyit-com-changes-api
- baseURL: https://api.lemmebuyit.com/v1
  baseurl_source: declared
  description: Promotional offers (coupons, sales, deals) sourced directly from retailer and brand promotion APIs into our unified data stack.
  name: LemMeBuyIt Promotions API
  slug: lemmebuyit-com-promotions-api
- baseURL: https://api.lemmebuyit.com/v1
  baseurl_source: declared
  description: Operations related to retailers and their products.
  name: LemMeBuyIt Retailers API
  slug: lemmebuyit-com-retailers-api
- baseURL: https://api.lemmebuyit.com/v1
  baseurl_source: declared
  description: API health and status checks.
  name: LemMeBuyIt Status API
  slug: lemmebuyit-com-status-api
artifact_total: 19
asyncapis:
- description: ''
  name: Lemmebuyit Com Webhooks
  slug: lemmebuyit-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lemmebuyit-com/agentic-access/lemmebuyit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lemmebuyit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lemmebuyit-com/plans/lemmebuyit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemmebuyit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/rules/lemmebuyit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lemmebuyit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/json-ld/lemmebuyit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lemmebuyit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/vocabulary/lemmebuyit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lemmebuyit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lemmebuyit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/asyncapi/lemmebuyit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lemmebuyit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/data-model/lemmebuyit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lemmebuyit-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lemmebuyit-com/authentication/lemmebuyit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lemmebuyit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/errors/lemmebuyit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lemmebuyit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lemmebuyit-com/conformance/lemmebuyit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemmebuyit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lemmebuyit-com/llms/lemmebuyit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemmebuyit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lemmebuyit-com/well-known/lemmebuyit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lemmebuyit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lemmebuyit-com/hosts/lemmebuyit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemmebuyit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lemmebuyit-com/vendors/lemmebuyit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lemmebuyit-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lemmebuyit.com/status
- group: auth
  title: ''
  type: Security
  url: https://www.lemmebuyit.com/security
- group: auth
  href: https://artifacts.apis.io/lemmebuyit-com/security/lemmebuyit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lemmebuyit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lemmebuyit-com/security/lemmebuyit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemmebuyit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lemmebuyit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lemmebuyit.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lemmebuyit.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lemmebuyit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.lemmebuyit.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lemmebuyit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lemmebuyit.com/privacy
created: '2026-11-15'
description: LemMeBuyIt provides real‑time product intelligence for retail, continuously refreshing pricing, availability, price history and promotions across 100+ U.S. retailers. Their platform offers an MCP API for AI agents, a browser extension, and various plans for brands, data teams, resellers and developers to query structured retail data in real time.
image: https://lemmebuyit.com/opengraph-image?030ac57582c5cd61
json_schemas:
- name: Change
  property_count: 35
  slug: lemmebuyit-com-change
- name: Product
  property_count: 52
  slug: lemmebuyit-com-product
- name: Promotion
  property_count: 17
  slug: lemmebuyit-com-promotion
- name: Retailer
  property_count: 5
  slug: lemmebuyit-com-retailer
- name: ShoppingProductListResponse
  property_count: 4
  slug: lemmebuyit-com-shopping-product-list-response
- name: ShoppingProduct
  property_count: 50
  slug: lemmebuyit-com-shopping-product
jsonld:
- class_count: 23
  name: Lemmebuyit Com Context
  property_count: 178
  slug: lemmebuyit-com-context
layout: provider
modified: '2026-11-15'
name: LemMeBuyIt
nav: Providers
network: true
overview: 'LemMeBuyIt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Changes API, Promotions API, Retailers API, and 1 more. Tagged areas include Retail, Real-Time Data, Product Intelligence, and AI Agents.


  The LemMeBuyIt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LemMeBuyIt''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 21 more developer resources.'
plans:
- name: LemMeBuyIt Plans Pricing
  plan_count: 5
  slug: lemmebuyit-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LemMeBuyIt API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 5
  slug: lemmebuyit-com-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.11
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 71.9
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lemmebuyit-com/lemmebuyit-com-2026-12-08T224336.png
security:
- kind: authentication
  name: LemMeBuyIt Authentication
  slug: lemmebuyit-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LemMeBuyIt Domain Security
  slug: lemmebuyit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LemMeBuyIt Vulnerability Disclosure
  slug: lemmebuyit-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: get-promotion
  slug: lemmebuyit-com-get-promotion
  url: https://artifacts.apis.io/lemmebuyit-com/skills/lemmebuyit-com-get-promotion.md
slug: lemmebuyit-com
tags:
- Retail
- Real-Time Data
- Product Intelligence
- AI Agents
website: https://www.lemmebuyit.com/
---
