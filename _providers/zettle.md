---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.zettle.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.paypal.com/us/business/pos-system — a different registrable domain (zettle.com -> paypal.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zettle Agentic Access
  operation_count: 3
  slug: zettle-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: OAuth 2.0 authentication and authorisation for Zettle APIs. Supports authorisation code grant with PKCE for mobile and partner-hosted apps.
  name: Zettle OAuth API
  slug: zettle-oauth-api
- description: Retrieve purchase transaction history, individual purchase records, and refund data for a merchant account.
  name: Zettle Purchase API
  slug: zettle-purchase-api
- description: Manage the merchant product catalogue including products, variants, prices, and categories.
  name: Zettle Product Library API
  slug: zettle-product-library-api
- description: Track stock levels and inventory movements across merchant locations. Default rate limit is 4 requests per second.
  name: Zettle Inventory API
  slug: zettle-inventory-api
- description: Upload and manage product images used in the Zettle product library and POS display.
  name: Zettle Image API
  slug: zettle-image-api
- description: Issue, redeem, and manage gift cards for Zettle merchants.
  name: Zettle Giftcard API
  slug: zettle-giftcard-api
- baseURL: https://oauth.zettle.com
  baseurl_source: declared
  description: The accounts API from Zettle — 2 operation(s) for accounts.
  name: Zettle Accounts API
  slug: zettle-accounts-api
- baseURL: https://oauth.zettle.com
  baseurl_source: declared
  description: The payout API from Zettle — 1 operation(s) for payout.
  name: Zettle Payout API
  slug: zettle-payout-api
artifact_total: 27
asyncapis:
- description: ''
  name: Zettle Webhooks
  slug: zettle-webhooks
collections:
- collection_type: open
  name: Finance accounts API
  slug: open-zettle-accounts-api
- collection_type: open
  name: Finance accounts payout API
  slug: open-zettle-payout-api
common:
- group: design
  href: https://artifacts.apis.io/zettle/rules/zettle-rules.yml
  title: ''
  type: Spectral
  url: rules/zettle-rules.yml
- group: design
  href: https://artifacts.apis.io/zettle/rules/zettle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zettle-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zettle/json-ld/zettle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zettle-context.jsonld
- group: design
  href: https://artifacts.apis.io/zettle/vocabulary/zettle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zettle-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zettle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zettle/asyncapi/zettle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zettle-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/zettle/changelog/zettle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zettle-changelog.yml
- group: design
  href: https://artifacts.apis.io/zettle/errors/zettle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zettle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zettle/conformance/zettle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zettle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zettle/well-known/zettle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zettle-well-known.yml
- group: other
  href: https://artifacts.apis.io/zettle/hosts/zettle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zettle-hosts.yml
- group: build
  href: https://artifacts.apis.io/zettle/integrations/zettle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zettle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zettle/vendors/zettle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zettle-vendors.yml
- group: build
  href: https://artifacts.apis.io/zettle/packages/zettle-packages.yml
  title: ''
  type: SDKs
  url: packages/zettle-packages.yml
- group: build
  href: https://artifacts.apis.io/zettle/packages/zettle-packages.yml
  title: ''
  type: Packages
  url: packages/zettle-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.zettle.com/
- group: agent
  href: https://artifacts.apis.io/zettle/agentic-access/zettle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zettle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zettle/security/zettle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zettle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zettle/authentication/zettle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zettle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zettle/scopes/zettle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zettle-scopes.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zettle.com/docs/get-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/izettle
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zettle/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zettle.com/gb/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zettle.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Zettle
- group: commercial
  href: https://artifacts.apis.io/zettle/plans/zettle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zettle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zettle/rate-limits/zettle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zettle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zettle/finops/zettle-finops.yml
  title: ''
  type: FinOps
  url: finops/zettle-finops.yml
coverage:
  checked: '2026-12-22'
  detail: Documentation pages are rendered as JavaScript SPAs with no accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.zettle.com/docs/api/finance/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Zettle by PayPal is a cloud-based point-of-sale platform (formerly iZettle) that provides REST APIs for managing product inventory, processing card payments, tracking purchases, handling refunds, and accessing merchant financial and account data.
examples:
- key_count: 3
  name: Zettle Get Account Balance Example
  slug: zettle-get-account-balance-example
- key_count: 3
  name: Zettle Get Payout Info Example
  slug: zettle-get-payout-info-example
- key_count: 3
  name: Zettle Get Transactions Example
  slug: zettle-get-transactions-example
finops:
- has_sources: false
  method: generated
  name: Zettle Finops
  primary_unit: ''
  service_category: ''
  slug: zettle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zettle.png
json_schemas:
- name: Zettle Account Balance
  property_count: 2
  slug: zettle-account-balance
- name: Zettle Payout Info
  property_count: 5
  slug: zettle-payout-info
- name: Zettle Transaction
  property_count: 4
  slug: zettle-transaction
jsonld:
- class_count: 4
  name: Zettle Context
  property_count: 13
  slug: zettle-context
layout: provider
modified: '2026-06-13'
name: Zettle
nav: Providers
network: true
overview: 'Zettle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Payout API, and 6 more. Tagged areas include Point-of-Sale, Payments, Inventory, Finance, and PayPal.


  The Zettle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Zettle''s developer surface includes changelog, authentication, documentation, pricing, and 25 more developer resources.'
plans:
- name: Zettle Plans Pricing
  plan_count: 1
  slug: zettle-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: Zettle Rate Limits
  slug: zettle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zettle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zettle-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Zettle API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: zettle-rules
scopes:
- name: Zettle Scopes
  scope_count: 1
  slug: zettle-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    base: 41.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.03
  coverage:
    artifact_dirs: 32
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zettle/zettle-2026-06-20T201853.png
security:
- kind: authentication
  name: Zettle Authentication
  slug: zettle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zettle Domain Security
  slug: zettle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zettle
tags:
- Point-of-Sale
- Payments
- Inventory
- Finance
- PayPal
- Card Payments
- Merchant Services
website: https://www.zettle.com/
---
