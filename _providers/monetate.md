---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.monetate.net/api/data/v1/{retailerShortname}/production
  baseurl_source: declared
  description: Create and manage data schemas and send customer, product and catalog data into Monetate in real time for use by the decision engine. Covers schema CRUD, schema types, upload history, row-level data P
  name: Monetate Data API
  phrasing_intents:
  - id: getDataExampleSchema
    intent: Get an example data record
    question: How do I look up one example data record by id?
  - id: postDataExampleSchema
    intent: Create or update example_schema records
    question: How do I send new data into the example_schema table?
  phrasing_ops: 2
  slug: monetate-data-api
- baseURL: https://api.monetate.net/api/metadata/v1/{retailerShortname}/production
  baseurl_source: declared
  description: Read-only API returning metadata about a Monetate account so that experience, page-event and custom-target identifiers seen in engine responses and analytics exports can be resolved to human-interpret
  name: Monetate Metadata API
  phrasing_intents:
  - id: getMetadataCustomtarget
    intent: List custom targets
    question: What custom targets are configured in my account?
  - id: getMetadataCustomtargetByCustomtargetId
    intent: Get a custom target
    question: What details are stored for one custom target?
  - id: getMetadataPageevent
    intent: List page events
    question: What page events have been recorded for my site?
  - id: getMetadataPageeventByPageeventId
    intent: Get a page event
    question: What information is stored for one page event?
  - id: getMetadataVariant
    intent: List experience details
    question: What experiences are configured in my account?
  - id: getMetadataVariantByVariantId
    intent: Get an experience
    question: What are the details of one experience?
  - id: getMetadataExperienceSummary
    intent: List experience summaries
    question: What experience summaries exist in my account?
  - id: getMetadataExperienceSummaryByExperienceSummaryId
    intent: Get an experience summary
    question: What summary information is stored for one experience?
  phrasing_ops: 10
  slug: monetate-metadata-api
- description: Hosted Model Context Protocol server published on the monetate.com marketing site, advertised through RFC 8414 OAuth authorization-server metadata and RFC 9728 protected-resource metadata. Provided by
  name: Monetate Website MCP Server
  slug: monetate-website-mcp-server
- baseURL: https://engine.monetate.net/api/engine/v1
  baseurl_source: declared
  description: The Decision API from Monetate — 1 operation(s) for decision.
  name: Monetate Decision API
  phrasing_intents:
  - id: decide
    intent: Request a personalization decision for a device
    question: How do I ask the engine for personalized actions when a user visits my site?
  phrasing_ops: 1
  slug: monetate-decision-api
- baseURL: https://engine.monetate.net/api/engine/v1
  baseurl_source: declared
  description: Product Catalog related endpoints.
  name: Monetate Product Catalog API
  phrasing_intents:
  - id: getDefaultcatalog
    intent: List default catalogs for an account
    question: Which default catalog is set for my account?
  - id: postDefaultcatalog
    intent: Set a default catalog for an account
    question: How do I set a default catalog for an account?
  - id: postBulkDefaultcatalog
    intent: Set default catalogs for several accounts
    question: Can I set default catalogs for many accounts at once?
  phrasing_ops: 3
  slug: monetate-product-catalog-api
- baseURL: https://engine.monetate.net/api/engine/v1
  baseurl_source: declared
  description: Schema related endpoints.
  name: Monetate Schema API
  phrasing_intents:
  - id: getSchema
    intent: List active schemas for decisioning
    question: Which schemas are currently active for targeting?
  - id: postSchema
    intent: Create a schema for sending data
    question: How do I send data to Monetate?
  - id: getSchemaBySchemaName
    intent: Get a schema's details
    question: What fields does a particular schema have?
  - id: patchSchemaBySchemaName
    intent: Update a data schema
    question: How do I add new columns to an existing data schema?
  - id: getSchematype
    intent: List schema types and specs
    question: What schema types does Monetate support?
  - id: getSchematypeBySchemaType
    intent: Get a schema type's details
    question: What fields does the event schema type require?
  phrasing_ops: 6
  slug: monetate-schema-api
- baseURL: https://api.monetate.net/api/auth/v0
  baseurl_source: contract
  description: API methods for manipulating tokens.
  name: Monetate Token API
  phrasing_intents:
  - id: getRefresh
    intent: Request a refreshed token
    question: How do I get a new token to use for authenticated requests?
  phrasing_ops: 1
  slug: monetate-token-api
- baseURL: https://engine.monetate.net/api/engine/v1
  baseurl_source: declared
  description: File upload related endpoints.
  name: Monetate Upload API
  phrasing_intents:
  - id: getUploadBySchemaName
    intent: Get upload history for a schema
    question: What is the status of the most recent upload for a given schema?
  phrasing_ops: 1
  slug: monetate-upload-api
artifact_total: 25
collections:
- collection_type: open
  name: Monetate Auth API
  slug: open-monetate-auth-api
- collection_type: open
  name: Monetate Data API
  slug: open-monetate-data-api
- collection_type: open
  name: Monetate Engine API
  slug: open-monetate-engine-api
- collection_type: open
  name: Monetate Metadata API
  slug: open-monetate-metadata-api
common:
- group: company
  title: ''
  type: Blog
  url: https://monetate.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://monetate.com/feed/
- group: other
  href: https://artifacts.apis.io/monetate/overlays/monetate-engine-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monetate-engine-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/monetate/overlays/monetate-auth-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monetate-auth-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://monetate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.monetate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monetate.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.monetate.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.monetate.com/engine-api/engine-api-startup-guide
- group: operate
  title: ''
  type: Support
  url: https://monetate.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.monetate.com/docs
- group: company
  title: ''
  type: Blog
  url: https://monetate.com/media-type/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/monetate
- group: commercial
  title: ''
  type: Pricing
  url: https://monetate.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/monetate/plans/monetate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monetate-plans-pricing.yml
- group: start
  title: ''
  type: Login
  url: https://marketer.monetate.net/auth/login/
- group: start
  title: ''
  type: SignUp
  url: https://monetate.com/demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monetate.com/website-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monetate.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://monetate.statuspage.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.monetate.com/docs/release-notes
- group: operate
  href: https://artifacts.apis.io/monetate/changelog/monetate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monetate-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.monetate.com/
- group: auth
  href: https://artifacts.apis.io/monetate/security/monetate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monetate-trust-center.yml
- group: design
  href: https://artifacts.apis.io/monetate/lifecycle/monetate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monetate-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/monetate/authentication/monetate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monetate-authentication.yml
- group: design
  href: https://artifacts.apis.io/monetate/conventions/monetate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monetate-conventions.yml
- group: design
  href: https://artifacts.apis.io/monetate/errors/monetate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monetate-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/monetate/rate-limits/monetate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monetate-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/monetate/conformance/monetate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monetate-conformance.yml
- group: design
  href: https://artifacts.apis.io/monetate/data-model/monetate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monetate-data-model.yml
- group: auth
  href: https://artifacts.apis.io/monetate/security/monetate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monetate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/monetate/well-known/monetate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monetate-well-known.yml
- group: agent
  href: https://artifacts.apis.io/monetate/llms/monetate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monetate-llms.txt
- group: build
  href: https://artifacts.apis.io/monetate/packages/monetate-packages.yml
  title: ''
  type: Packages
  url: packages/monetate-packages.yml
- group: build
  href: https://artifacts.apis.io/monetate/packages/monetate-packages.yml
  title: ''
  type: SDKs
  url: packages/monetate-packages.yml
- group: agent
  href: https://artifacts.apis.io/monetate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/monetate/terms/monetate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monetate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monetate/privacy/monetate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monetate-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/monetate/data-license/monetate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monetate-data-license.yml
created: '2026-08-12'
description: Monetate is an enterprise experience-optimization and personalization platform for ecommerce and digital businesses, delivering A/B and multivariate testing, automated 1:1 personalization, product and content recommendations, personalized search, dynamic bundles, social proof and product badging across web, mobile, email and in-store channels. Its decision engine is exposed to developers through four public REST APIs — the Engine API (real-time decision requests), the Data API (schema definition, customer/product data ingestion and default catalog management), the Metadata API (accounts, experiences, page events and custom targets) and the Auth API (bearer-token issue and refresh) — plus a browser JavaScript API and native SDKs for iOS, Android, React Web and React Native. Monetate operates as part of Kibo Commerce.
finops:
- has_sources: true
  method: derived
  name: Monetate Finops
  primary_unit: ''
  service_category: ''
  slug: monetate-finops
  template: true
image: https://images.archbee.com/ceIfEvQHzQk1IVxoRWUh7/48dIncdY24xPwZLOvfSEr_horizontal-pink-blue-800px.png
layout: provider
mcp_servers:
- description: Remote MCP server at monetate.com over HTTP.
  name: Monetate MCP Server
  slug: monetate-website-mcp
modified: '2026-10-06'
name: Monetate
nav: Providers
network: true
overview: 'Monetate publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data API, Metadata API, Decision API, and 5 more. Tagged areas include Company, Personalization, Experience Optimization, A/B Testing, and E-Commerce.


  The Monetate catalog on APIs.io includes 1 Spectral governance ruleset.


  Monetate''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Monetate Plans Pricing
  plan_count: 0
  slug: monetate-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Monetate Rate Limits
  slug: monetate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Monetate API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 9
  slug: monetate-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 50.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 56.4
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/monetate/monetate-2026-08-17T081059.png
security:
- kind: authentication
  name: Monetate Authentication
  slug: monetate-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Monetate Domain Security
  slug: monetate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Monetate Vulnerability Disclosure
  slug: monetate-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Monetate Trust Center
  slug: monetate-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: monetate-load-customer-data
  slug: monetate-load-customer-data
  url: https://artifacts.apis.io/monetate/skills/monetate-load-customer-data.md
- name: monetate-mint-api-token
  slug: monetate-mint-api-token
  url: https://artifacts.apis.io/monetate/skills/monetate-mint-api-token.md
- name: monetate-request-decisions
  slug: monetate-request-decisions
  url: https://artifacts.apis.io/monetate/skills/monetate-request-decisions.md
- name: monetate-resolve-experience-metadata
  slug: monetate-resolve-experience-metadata
  url: https://artifacts.apis.io/monetate/skills/monetate-resolve-experience-metadata.md
slug: monetate
tags:
- Company
- Personalization
- Experience Optimization
- A/B Testing
- E-Commerce
- Product Recommendations
- Personalized Search
- Marketing
- Customer Data
- Retail
- Decision Engine
website: https://monetate.com/
---
