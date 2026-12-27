---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: GraphQL queries for the dispensaries/retailers connected to your Dutchie Plus account - retailer metadata, address, hours, accepted order types (pickup/delivery), and pricing types (recreational/medic
  name: Dutchie Plus Retailers API
  slug: dutchie-plus-retailers-api
- description: The core headless-storefront query. `menu(filter, pagination)` returns a retailer's live product catalog - each Product carries brand, category, strainType, description, image, CBD/THC potency, and pr
  name: Dutchie Plus Menu API
  slug: dutchie-plus-menu-api
- description: GraphQL queries for a retailer's active specials, deals, and promotions - the discount programs surfaced on the menu that produce the special variant prices (specialPriceRec / specialPriceMed) returne
  name: Dutchie Plus Specials API
  slug: dutchie-plus-specials-api
- description: The stateful cart and order lifecycle via GraphQL mutations - `createCheckout`, `addItem`, `updateQuantity`, `removeItem`, and `updateCheckout` (order type / pricing type), plus the `checkout(id)` que
  name: Dutchie Plus Checkout API
  slug: dutchie-plus-checkout-api
- baseURL: https://mcp.pos.dutchie.com
  baseurl_source: declared
  description: Dutchie API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Dutchie API
  slug: dutchie-api
artifact_total: 20
asyncapis:
- description: ''
  name: Dutchie Webhooks
  slug: dutchie-webhooks
collections:
- collection_type: open
  name: Dutchie Plus GraphQL API
  slug: open-dutchie
common:
- group: build
  href: https://artifacts.apis.io/dutchie/cli/dutchie-cli.yml
  title: ''
  type: CLI
  url: cli/dutchie-cli.yml
- group: build
  href: https://artifacts.apis.io/dutchie/errors/dutchie-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/dutchie-decline-codes.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dutchie.com/
- group: design
  href: https://artifacts.apis.io/dutchie/rules/dutchie-rules.yml
  title: ''
  type: Spectral
  url: rules/dutchie-rules.yml
- group: design
  href: https://artifacts.apis.io/dutchie/json-ld/dutchie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dutchie-context.jsonld
- group: design
  href: https://artifacts.apis.io/dutchie/vocabulary/dutchie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dutchie-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dutchie/asyncapi/dutchie-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dutchie-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dutchie/data-model/dutchie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dutchie-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dutchie/changelog/dutchie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dutchie-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dutchie/security/dutchie-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dutchie-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dutchie/conformance/dutchie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dutchie-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dutchie/llms/dutchie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dutchie-llms.txt
- group: auth
  href: https://artifacts.apis.io/dutchie/well-known/dutchie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dutchie-security.txt
- group: auth
  href: https://artifacts.apis.io/dutchie/well-known/dutchie-plus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dutchie-plus-security.txt
- group: auth
  href: https://artifacts.apis.io/dutchie/well-known/dutchie-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dutchie-api-security.txt
- group: agent
  href: https://artifacts.apis.io/dutchie/well-known/dutchie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dutchie-well-known.yml
- group: other
  href: https://artifacts.apis.io/dutchie/hosts/dutchie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dutchie-hosts.yml
- group: build
  href: https://artifacts.apis.io/dutchie/integrations/dutchie-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dutchie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dutchie/vendors/dutchie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dutchie-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dutchie.com/dutchie-core-docs/dutchie-ecommerce-pro-sdk/getting-started/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://dutchie.com/business/blog
- group: auth
  href: https://artifacts.apis.io/dutchie/security/dutchie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dutchie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dutchie/security/dutchie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dutchie-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetDutchie
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dutchie
- group: company
  title: ''
  type: Website
  url: https://dutchie.com
- group: commercial
  href: https://artifacts.apis.io/dutchie/plans/dutchie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dutchie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dutchie/rate-limits/dutchie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dutchie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dutchie/finops/dutchie-finops.yml
  title: ''
  type: FinOps
  url: finops/dutchie-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getdutchie/bilda-toolbelt
coverage:
  checked: '2026-12-08'
  detail: Docs are provided as markdown pages without an OpenAPI/GraphQL/AsyncAPI file.
  evidence:
  - status: 404
    url: https://api.dutche.com/openapi.json
  - status: 200
    url: https://docs.dutchie.com/dutchie-core-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-03'
description: Dutchie is a cannabis retail technology platform providing point of sale, ecommerce, and payments for dispensaries. Its headless commerce product, Dutchie Plus, exposes a GraphQL API (endpoint https://plus.dutchie.com/plus/2021-07/graphql) that lets developers build fully custom, branded dispensary storefronts against Dutchie's ecommerce backend - querying retailer menus, products, variants, potency, and specials, and driving a stateful cart/checkout that respects cannabis compliance, inventory, taxes, and per-state rules. Requests are GraphQL POST operations authenticated with a per-retailer Bearer API key. Note - Dutchie has announced a 2026 sunset/deprecation of the Plus headless commerce API.
finops:
- has_sources: true
  method: generated
  name: Dutchie Finops
  primary_unit: ''
  service_category: Commerce and Retail
  slug: dutchie-finops
  template: false
graphqls:
- description: Dutchie Plus is Dutchie's headless cannabis-commerce API. It lets developers build
  name: Dutchie Plus GraphQL API
  slug: dutchie-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dutchie.png
json_schemas:
- name: GetDutchieCoreDocsDutchieCoreDocsDutchiePosMcpIndexMdRespons
  property_count: 3
  slug: dutchie-get-dutchie-core-docs-dutchie-core-docs-dutchie-pos-mcp-index-md-respons
- name: GetDutchieCoreDocsDutchieEcommerceProSdkApiReferenceHooksMdR
  property_count: 1
  slug: dutchie-get-dutchie-core-docs-dutchie-ecommerce-pro-sdk-api-reference-hooks-md-r
- name: GetDutchieCoreDocsDutchieEcommerceProSdkGuidesTestingMdRespo
  property_count: 1
  slug: dutchie-get-dutchie-core-docs-dutchie-ecommerce-pro-sdk-guides-testing-md-respo
- name: GetDutchieCoreDocsDutchieEcommerceProSdkReadmeMdResponse
  property_count: 3
  slug: dutchie-get-dutchie-core-docs-dutchie-ecommerce-pro-sdk-readme-md-response
- name: PostMcpRequest
  property_count: 4
  slug: dutchie-post-mcp-request
jsonld:
- class_count: 5
  name: Dutchie Context
  property_count: 8
  slug: dutchie-context
layout: provider
modified: '2026-10-06'
name: Dutchie
nav: Providers
network: true
overview: 'Dutchie is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Dispensary, Retail, E-Commerce, and Point-of-Sale.


  The Dutchie catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dutchie''s developer surface includes CLI, documentation, changelog, getting-started guide, engineering blog, and 25 more developer resources.'
plans:
- name: Dutchie Plans Pricing
  plan_count: 2
  slug: dutchie-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Dutchie Rate Limits
  slug: dutchie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Dutchie API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 6
  slug: dutchie-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    base: 33.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 38.4
    developer_ergonomics: 29.5
    discoverability: 89.3
    operational_transparency: 40.5
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dutchie Domain Security
  slug: dutchie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dutchie Vulnerability Disclosure
  slug: dutchie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dutchie
tags:
- Cannabis
- Dispensary
- Retail
- E-Commerce
- Point-of-Sale
- Headless Commerce
- GraphQL
- Menus
- Checkout
website: https://dutchie.com
---
