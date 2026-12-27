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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Triple Whale Agentic Access
  operation_count: 17
  slug: triple-whale-agentic-access
  summary_line: 17 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.triplewhale.com
  baseurl_source: declared
  description: The API Keys API from Triple Whale — 1 operation(s) for api keys.
  name: Triple Whale API Keys API
  phrasing_intents:
  - id: validate-your-triple-whale-api-key
    intent: Check that an API key is valid
    question: How can I test whether my Triple Whale API key actually works?
  phrasing_ops: 1
  slug: triple-whale-api-keys-api
- baseURL: https://api.triplewhale.com
  baseurl_source: declared
  description: The Compliance API from Triple Whale — 1 operation(s) for compliance.
  name: Triple Whale Compliance API
  phrasing_intents:
  - id: create-compliance-request
    intent: Request deletion of a customer's personal data
    question: How do I get a customer's PII deleted or masked for a GDPR request in Triple Whale?
  phrasing_ops: 1
  slug: triple-whale-compliance-api
- baseURL: https://api.triplewhale.com
  baseurl_source: declared
  description: The Data In API from Triple Whale — 10 operation(s) for data in.
  name: Triple Whale Data In API
  phrasing_intents:
  - id: create-ad-record
    intent: Upload ad performance data
    question: How do I send ad spend and performance from an unsupported ad platform into Triple Whale?
  - id: create-order-record
    intent: Upload one order from a custom sales platform
    question: How do I push a single order from my custom storefront into Triple Whale?
  - id: bulk-create-order-records
    intent: Upload a batch of orders at once
    question: How can I backfill thousands of historical orders from a custom platform in batches?
  - id: create-subscription-record
    intent: Upload a customer subscription
    question: How do I send subscription data from my subscription app into Triple Whale?
  - id: create-product-record
    intent: Upload a product and its variants
    question: How do I add products from a custom sales platform to Triple Whale's catalog?
  - id: create-pps-record
    intent: Upload a post-purchase survey response
    question: How do I import post-purchase survey answers from my survey tool?
  - id: create-customer-record
    intent: Upload a customer profile
    question: How do I send customer profiles with marketing consent into Triple Whale?
  - id: enrich-orders-data
    intent: Add costs or tags to an existing Shopify-style order
    question: How do I add shipping costs to orders that already came in from Shopify?
  phrasing_ops: 10
  slug: triple-whale-data-in-api
- baseURL: https://api.triplewhale.com
  baseurl_source: declared
  description: The Data Out API from Triple Whale — 4 operation(s) for data out.
  name: Triple Whale Data Out API
  phrasing_intents:
  - id: data-out-execute-natural-language-query-moby
    intent: Ask a data question in plain English
    question: Can I ask my store data a question in plain English and get results back?
  - id: data-out-execute-custom-sql-query
    intent: Run a SQL query against store data
    question: How can I run my own SQL against my shop's tables?
  - id: get-customer-journey-attribution-data
    intent: Export customer journeys with Pixel attribution
    question: How do I export the touchpoint journey for every customer who ordered last month?
  - id: get-summary-page-data
    intent: Get Summary Page metrics for a period
    question: How do I pull the numbers shown on my Summary dashboard programmatically?
  phrasing_ops: 4
  slug: triple-whale-data-out-api
- baseURL: https://api.triplewhale.com
  baseurl_source: declared
  description: The bi API from Triple Whale — 1 operation(s) for bi.
  name: Triple Whale Bi API
  phrasing_intents:
  - id: bi-avg-get
    intent: Get average BI metrics by platform and segment
    question: What are the average BI metrics for stores in my category?
  phrasing_ops: 1
  slug: triple-whale-bi-api
artifact_total: 28
collections:
- collection_type: postman
  name: Triple Whale API Keys API
  slug: postman-triple-whale-api-keys-api
- collection_type: postman
  name: Triple Whale API Keys Compliance API
  slug: postman-triple-whale-compliance-api
- collection_type: postman
  name: Triple Whale API Keys Data In API
  slug: postman-triple-whale-data-in-api
- collection_type: postman
  name: Triple Whale API Keys Data Out API
  slug: postman-triple-whale-data-out-api
- collection_type: open
  name: Triple Whale API Keys API
  slug: open-triple-whale-api-keys-api
- collection_type: open
  name: Triple Whale API Keys Compliance API
  slug: open-triple-whale-compliance-api
- collection_type: open
  name: Triple Whale API Keys Data In API
  slug: open-triple-whale-data-in-api
- collection_type: open
  name: Triple Whale API Keys Data Out API
  slug: open-triple-whale-data-out-api
common:
- group: other
  href: https://artifacts.apis.io/triple-whale/capabilities/triple-whale-capability-edges.yml
  title: Triple Whale Business Capability Map
  type: CapabilityMap
  url: capabilities/triple-whale-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Triple-Whale/triple-whale-public-apis/issues
- group: other
  href: https://artifacts.apis.io/triple-whale/overlays/triple-whale-bi-benchmarks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triple-whale-bi-benchmarks-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/triple-whale/overview
- group: agent
  href: https://artifacts.apis.io/triple-whale/agentic-access/triple-whale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/triple-whale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/triple-whale/security/triple-whale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/triple-whale-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/triple-whale/security/triple-whale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triple-whale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/triple-whale/authentication/triple-whale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triple-whale-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.triplewhale.com
- group: docs
  title: ''
  type: Documentation
  url: https://triplewhale.readme.io/reference/introduction-to-the-triple-whale-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Triple-Whale
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triple-whale
- group: company
  title: ''
  type: Blog
  url: https://www.triplewhale.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.triplewhale.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.triplewhale.com
- group: other
  title: ''
  type: X
  url: https://x.com/triplewhale
- group: commercial
  href: https://artifacts.apis.io/triple-whale/plans/triple-whale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triple-whale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/triple-whale/rate-limits/triple-whale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triple-whale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/triple-whale/finops/triple-whale-finops.yml
  title: ''
  type: FinOps
  url: finops/triple-whale-finops.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/json-ld/triple-whale-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/triple-whale-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.triplewhale.com/
- group: docs
  title: ''
  type: APIReference
  url: https://triplewhale.readme.io/reference/introduction-to-the-triple-whale-api
- group: start
  title: ''
  type: GettingStarted
  url: https://triplewhale.readme.io/reference/api-setup-guide-for-custom-sales-platform
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.triplewhale.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.triplewhale.com/signup-free
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.triplewhale.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.triplewhale.com/pages/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Triple-Whale
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Triple-Whale/triple-whale-public-apis
- group: build
  href: https://artifacts.apis.io/triple-whale/packages/triple-whale-packages.yml
  title: ''
  type: Packages
  url: packages/triple-whale-packages.yml
- group: build
  href: https://artifacts.apis.io/triple-whale/packages/triple-whale-packages.yml
  title: ''
  type: SDKs
  url: packages/triple-whale-packages.yml
- group: build
  href: https://artifacts.apis.io/triple-whale/cli/triple-whale-cli.yml
  title: ''
  type: CLI
  url: cli/triple-whale-cli.yml
- group: agent
  href: https://artifacts.apis.io/triple-whale/mcp/triple-whale-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/triple-whale-mcp.yml
- group: build
  href: https://artifacts.apis.io/triple-whale/mcp/triple-whale-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/triple-whale-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/triple-whale/llms/triple-whale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triple-whale-llms.txt
- group: agent
  href: https://artifacts.apis.io/triple-whale/well-known/triple-whale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triple-whale-well-known.yml
- group: auth
  href: https://artifacts.apis.io/triple-whale/scopes/triple-whale-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/triple-whale-scopes.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/conventions/triple-whale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/triple-whale-conventions.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/conventions/triple-whale-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/triple-whale-conventions.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/errors/triple-whale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/triple-whale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/lifecycle/triple-whale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/triple-whale-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/triple-whale/changelog/triple-whale-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/triple-whale-changelog.yml
- group: design
  href: https://artifacts.apis.io/triple-whale/conformance/triple-whale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triple-whale-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.triplewhale.com/
- group: design
  href: https://artifacts.apis.io/triple-whale/data-model/triple-whale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/triple-whale-data-model.yml
- group: agent
  href: https://artifacts.apis.io/triple-whale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/triple-whale/overlays/triple-whale-api-keys-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triple-whale-api-keys-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/triple-whale/overlays/triple-whale-compliance-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triple-whale-compliance-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/triple-whale/overlays/triple-whale-data-in-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triple-whale-data-in-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/triple-whale/overlays/triple-whale-data-out-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/triple-whale-data-out-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/triple-whale/terms/triple-whale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/triple-whale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/triple-whale/privacy/triple-whale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/triple-whale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/triple-whale/eligibility/triple-whale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/triple-whale-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/triple-whale/ai-preferences/triple-whale-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/triple-whale-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/triple-whale/data-license/triple-whale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/triple-whale-data-license.yml
created: '2026-06-13'
description: E-commerce analytics and attribution platform for Shopify brands with a REST API for accessing pixel data, cohort analytics, creative metrics, and blended ROAS. Offers a two-way data highway with Data-In and Data-Out APIs supporting OAuth2 and API key authentication.
finops:
- has_sources: true
  method: derived
  name: Triple Whale Finops
  primary_unit: ''
  service_category: ''
  slug: triple-whale-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triple-whale.png
json_schemas:
- name: Triple Whale Ad Record
  property_count: 10
  slug: triple-whale-ad
- name: Triple Whale Order
  property_count: 19
  slug: triple-whale-order
jsonld:
- class_count: 0
  name: Triple Whale Context
  property_count: 37
  slug: triple-whale-context
layout: provider
mcp_servers:
- description: Triple Whale ships an MCP surface in two distinct forms. A hosted remote server at https://mcp.triplewhale.com/sse answers JSON-RPC over HTTP and is protected by OAuth 2.1 (PKCE S256, dynamic client r
  name: Triple Whale MCP (Moby)
  slug: triple-whale-mcp-moby
modified: '2026-08-13'
name: Triple Whale
nav: Providers
network: true
overview: 'Triple Whale publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Keys API, Compliance API, Data In API, and 2 more. Tagged areas include E-Commerce, Analytics, Attribution, Shopify, and Pixel Tracking.


  The Triple Whale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Triple Whale''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, signup flow, and 48 more developer resources.'
plans:
- name: Triple Whale Plans Pricing
  plan_count: 4
  slug: triple-whale-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Triple Whale Rate Limits
  slug: triple-whale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Triple Whale — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: triple-whale-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.11
  coverage:
    artifact_dirs: 44
    catalog_earned: 81.3
    catalog_earned_first_party: 24.0
    catalog_gap: 33.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 14.4
    contract_quality: 67.4
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/triple-whale/triple-whale-2026-06-20T195726.png
security:
- kind: authentication
  name: Triple Whale Authentication
  slug: triple-whale-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Triple Whale Domain Security
  slug: triple-whale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Triple Whale Trust Center
  slug: triple-whale-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Ingest orders from a custom sales platform into Triple Whale
  slug: triple-whale-ingest-custom-sales-platform
  url: https://artifacts.apis.io/triple-whale/skills/triple-whale-ingest-custom-sales-platform.md
- name: Send offline pixel events and handle PII deletion requests
  slug: triple-whale-offline-events-and-compliance
  url: https://artifacts.apis.io/triple-whale/skills/triple-whale-offline-events-and-compliance.md
- name: Query Triple Whale analytics with SQL, Moby or the Summary Page
  slug: triple-whale-query-analytics
  url: https://artifacts.apis.io/triple-whale/skills/triple-whale-query-analytics.md
slug: triple-whale
tags:
- E-Commerce
- Analytics
- Attribution
- Shopify
- Pixel Tracking
- ROAS
- Direct to Consumer
- Marketing
website: https://www.triplewhale.com
---
