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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Greenspark Agentic Access
  operation_count: 67
  slug: greenspark-agentic-access
  summary_line: 67 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  description: The Account API from Greenspark — 3 operation(s) for account.
  name: Greenspark Account API
  phrasing_intents:
  - id: getCommunityPublicAccount
    intent: Get the community public profile
    question: What does the Greenspark community public profile show?
  - id: getPublicAccount
    intent: Get a public account (deprecated)
    question: Is the old public account endpoint still supported?
  - id: getPublicAccountV2
    intent: Get a public account (v2)
    question: What does the v2 public account endpoint return?
  phrasing_ops: 3
  slug: greenspark-account-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  description: The Email API from Greenspark — 14 operation(s) for email.
  name: Greenspark Email API
  phrasing_intents:
  - id: addDomain
    intent: Add an email domain (v1)
    question: How do I add a custom domain for email sending with the v1 email API?
  - id: fetchDomains
    intent: List v1 email domains
    question: How do I list the email domains I added through the v1 email API?
  - id: addDomainV2
    intent: Add an email domain
    question: How do I add a custom domain so I can send emails from it?
  - id: fetchDomainsV2
    intent: List email domains
    question: Which custom domains have I added for email sending?
  - id: addTemplate
    intent: Add an email template (v1)
    question: How do I add a notification template for email sending with the v1 email API?
  - id: fetchTemplates
    intent: List v1 email templates
    question: How do I list the email templates I added through the v1 email API?
  - id: addTemplateV2
    intent: Add an email template
    question: How do I add a notification template for email sending?
  - id: fetchTemplatesV2
    intent: List email templates
    question: What email templates do I have set up for sending?
  phrasing_ops: 20
  slug: greenspark-email-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  description: The Estimations API from Greenspark — 4 operation(s) for estimations.
  name: Greenspark Estimations API
  phrasing_intents:
  - id: fetchCarbonEstimateOfATransactionByMCC
    intent: Estimate a transaction's carbon footprint from its MCC
    question: How much carbon does a single transaction emit based on its merchant category code?
  - id: fetchCarbonEstimateOfATransactionByOpenBankingCategoryTypes
    intent: Estimate the carbon footprint of one transaction
    question: How much CO2 does a single transaction emit based on its category type?
  - id: fetchCarbonEstimateOfMultipleTransactionsByMCC
    intent: Estimate carbon footprint for many transactions by MCC
    question: Can I estimate carbon emissions for a batch of transactions from their merchant category codes?
  - id: fetchCarbonEstimateOfMultipleTransactionsByOpenBankingCategoryTypes
    intent: Estimate the carbon footprint of many transactions
    question: Can I get CO2 estimates for a batch of transactions in one call?
  phrasing_ops: 4
  slug: greenspark-estimations-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Impacts API from Greenspark — 5 operation(s) for impacts.
  name: Greenspark Impacts API
  phrasing_intents:
  - id: createImpact
    intent: Create an impact from a source and trigger
    question: How do I create an impact from a specific source and trigger?
  - id: createImpactBatch
    intent: Create many impacts in one request
    question: Can I create several impacts in a single request?
  - id: createTailoredImpact
    intent: Create a one-time impact for an account
    question: How do I create a one-time impact for a customer account?
  - id: getImpactPurchase
    intent: Look up one impact purchase
    question: What does a single impact purchase ledger entry contain?
  - id: getImpactPurchases
    intent: List all impact purchases
    question: Which impact purchases has my account made?
  phrasing_ops: 5
  slug: greenspark-impacts-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Projects API from Greenspark — 3 operation(s) for projects.
  name: Greenspark Projects API
  phrasing_intents:
  - id: getProject
    intent: Get a climate project
    question: What does a specific carbon offset project do?
  - id: getProjectCategories
    intent: List climate project categories
    question: What categories of climate projects are available?
  - id: getProjects
    intent: List climate projects
    question: Which carbon offset projects are available?
  phrasing_ops: 3
  slug: greenspark-projects-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  description: The Reports API from Greenspark — 15 operation(s) for reports.
  name: Greenspark Reports API
  phrasing_intents:
  - id: fetchAReportPage
    intent: Fetch a page of a deprecated report
    question: Can I still read a single page of an old report by its cursor?
  - id: fetchAverageSpendPerImpact
    intent: Report average spend per carbon offset
    question: How much does each customer on average spend on carbon offsets?
  - id: fetchCarbonByInterval
    intent: Get carbon impact spending per month
    question: How much has been spent on carbon offsets each month?
  - id: fetchImpactAmountByTypePerSourceReport
    intent: Get spending per impact type and source
    question: How much has been spent on each impact type per source?
  - id: fetchImpactAmountByTypePerTriggerReport
    intent: Report impact spending per trigger
    question: How much was spent on offsets by each trigger?
  - id: fetchImpactsByInterval
    intent: Get total impact spending per month
    question: How much has been spent on all impacts each month?
  - id: fetchPlasticByInterval
    intent: Get plastic impact spending per month
    question: How much has been spent on plastic recovery each month?
  - id: fetchRawReport
    intent: Export raw impact data (deprecated)
    question: Can I still export raw impact data with the deprecated v1 endpoint?
  phrasing_ops: 15
  slug: greenspark-reports-api
- baseURL: https://api.getgreenspark.com
  baseurl_source: declared
  description: The Widgets API from Greenspark — 17 operation(s) for widgets.
  name: Greenspark Widgets API
  phrasing_intents:
  - id: by-percentage-of-revenue-widget-v2
    intent: Get a by-percentage-of-revenue widget (v2)
    question: Can I get a by-percentage-of-revenue widget for my store with the v2 endpoint?
  - id: by-percentage-widget-v2
    intent: Get a by-percentage widget (v2)
    question: Can I get a by-percentage widget for my store with the v2 endpoint?
  - id: by-percentage-widget
    intent: Get a by-percentage widget
    question: Can I get a by-percentage widget for my store?
  - id: cart-widget-v2
    intent: Get a cart impact widget (v2)
    question: Can I get a cart impact widget for my store with the v2 endpoint?
  - id: cart-widget
    intent: Get a cart impact widget
    question: Can I get a cart impact widget for my store?
  - id: full-width-banner-v2
    intent: Generate a full-width impact banner
    question: Can I show my top impacts as a full-width banner with a customized image?
  - id: full-width-banner
    intent: Get a full-width stats banner
    question: Can I get a full-width banner for my store?
  - id: per-order-widget-v2
    intent: Get a per-order widget (v2)
    question: Can I get a per-order widget for my store with the v2 endpoint?
  phrasing_ops: 17
  slug: greenspark-widgets-api
artifact_total: 29
collections:
- collection_type: open
  name: Greenspark Climate Account API
  slug: open-greenspark-account-api
- collection_type: open
  name: Greenspark Climate Account Email API
  slug: open-greenspark-email-api
- collection_type: open
  name: Greenspark Climate Account Estimations API
  slug: open-greenspark-estimations-api
- collection_type: open
  name: Greenspark Climate Account Impacts API
  slug: open-greenspark-impacts-api
- collection_type: open
  name: Greenspark Climate Account Projects API
  slug: open-greenspark-projects-api
- collection_type: open
  name: Greenspark Climate Account Reports API
  slug: open-greenspark-reports-api
- collection_type: open
  name: Greenspark Climate Account Widgets API
  slug: open-greenspark-widgets-api
common:
- group: commercial
  href: https://artifacts.apis.io/greenspark/plans/greenspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greenspark-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/greenspark/capabilities/greenspark-capability-edges.yml
  title: Greenspark Business Capability Map
  type: CapabilityMap
  url: capabilities/greenspark-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.getgreenspark.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getgreenspark.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getgreenspark.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getgreenspark.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getgreenspark
- group: operate
  title: ''
  type: Support
  url: mailto:support@getgreenspark.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getgreenspark.com/pricing/business
- group: start
  title: ''
  type: SignUp
  url: https://app.getgreenspark.com/login
- group: start
  title: ''
  type: Login
  url: https://app.getgreenspark.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getgreenspark.com/utility/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.privasee.io/privacy-portal/61a7587adcff740014657fbf
- group: docs
  href: https://artifacts.apis.io/greenspark/openapi/_original/greenspark-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/greenspark-openapi.yml
- group: auth
  href: https://artifacts.apis.io/greenspark/authentication/greenspark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greenspark-authentication.yml
- group: agent
  href: https://artifacts.apis.io/greenspark/agentic-access/greenspark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greenspark-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/greenspark/security/greenspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenspark-domain-security.yml
- group: build
  href: https://artifacts.apis.io/greenspark/packages/greenspark-packages.yml
  title: ''
  type: Packages
  url: packages/greenspark-packages.yml
- group: build
  href: https://artifacts.apis.io/greenspark/packages/greenspark-packages.yml
  title: ''
  type: SDKs
  url: packages/greenspark-packages.yml
- group: agent
  href: https://artifacts.apis.io/greenspark/mcp/greenspark-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/greenspark-mcp.yml
- group: agent
  href: https://artifacts.apis.io/greenspark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/greenspark/llms/greenspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greenspark-llms.txt
- group: design
  href: https://artifacts.apis.io/greenspark/conventions/greenspark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/greenspark-conventions.yml
- group: design
  href: https://artifacts.apis.io/greenspark/lifecycle/greenspark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/greenspark-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/greenspark/errors/greenspark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greenspark-problem-types.yml
- group: start
  href: https://artifacts.apis.io/greenspark/sandbox/greenspark-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/greenspark-sandbox.yml
- group: design
  href: https://artifacts.apis.io/greenspark/components/greenspark-components.yml
  title: ''
  type: Components
  url: components/greenspark-components.yml
- group: design
  href: https://artifacts.apis.io/greenspark/conformance/greenspark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenspark-conformance.yml
- group: design
  href: https://artifacts.apis.io/greenspark/data-model/greenspark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greenspark-data-model.yml
- group: operate
  href: https://artifacts.apis.io/greenspark/changelog/greenspark-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/greenspark-changelog.yml
- group: other
  href: https://artifacts.apis.io/greenspark/overlays/greenspark-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/greenspark-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/greenspark/terms/greenspark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greenspark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greenspark/eligibility/greenspark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greenspark-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/greenspark/data-license/greenspark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/greenspark-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getgreenspark/mcp
created: '2026-07-17'
description: Greenspark is an Impact-as-a-Service platform that lets businesses embed climate and environmental action into their products and customer journeys. Its Climate API programmatically funds verified impacts — carbon offset, tree planting, ocean-plastic recovery, kelp restoration, clean water and bee protection — and provides carbon-footprint estimation (by Merchant Category Code or Open Banking category), impact reporting, email/notification templates, and embeddable impact widgets for storefronts. Authentication is a single x-api-key header with separate sandbox, demo and production environments. Greenspark ships six first-party TypeScript SDKs, a ReadMe-hosted MCP server, and packaged Agent Skills. Backed by Anthemis; profiled and enriched by the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Greenspark Finops
  primary_unit: subscription
  service_category: ''
  slug: greenspark-finops
  template: false
image: https://cdn.prod.website-files.com/611391a1477389e3857d8014/64cb3773a1ba8a68d73a88ad_greenspark-logo.svg
layout: provider
mcp_servers:
- description: 'Greenspark operates an official remote MCP server hosted by ReadMe at https://docs.getgreenspark.com/mcp. v1 is read-only: it exposes the Greenspark OpenAPI specs and guides for schema-aware answers, '
  name: Greenspark MCP Server
  slug: com-getgreenspark-greenspark-api
modified: '2026-07-19'
name: Greenspark
nav: Providers
network: true
overview: 'Greenspark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Email API, Estimations API, and 4 more. Tagged areas include Sustainability, Carbon Offset, Climate, Impact, and Carbon Estimation.


  The Greenspark catalog on APIs.io includes 1 Spectral governance ruleset.


  Greenspark''s developer surface includes documentation, API reference, support, pricing, signup flow, authentication, sandbox, and 28 more developer resources.'
plans:
- name: Greenspark Plans Pricing
  plan_count: 5
  slug: greenspark-plans-pricing
- name: Greenspark Price Estimates
  plan_count: 0
  slug: greenspark-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Greenspark API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 6
  slug: greenspark-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.53
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 59.8
    developer_ergonomics: 62.8
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/greenspark/greenspark-2026-07-25T220317.png
security:
- kind: authentication
  name: Greenspark Authentication
  slug: greenspark-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Greenspark Domain Security
  slug: greenspark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: greenspark-account
  slug: greenspark-account
  url: https://artifacts.apis.io/greenspark/skills/greenspark-account.md
- name: greenspark-auth-environments
  slug: greenspark-auth-environments
  url: https://artifacts.apis.io/greenspark/skills/greenspark-auth-environments.md
- name: greenspark-impact
  slug: greenspark-impact
  url: https://artifacts.apis.io/greenspark/skills/greenspark-impact.md
- name: greenspark-integration-workflow
  slug: greenspark-integration-workflow
  url: https://artifacts.apis.io/greenspark/skills/greenspark-integration-workflow.md
- name: greenspark-mcp
  slug: greenspark-mcp
  url: https://artifacts.apis.io/greenspark/skills/greenspark-mcp.md
- name: greenspark-projects
  slug: greenspark-projects
  url: https://artifacts.apis.io/greenspark/skills/greenspark-projects.md
- name: greenspark-reporting
  slug: greenspark-reporting
  url: https://artifacts.apis.io/greenspark/skills/greenspark-reporting.md
slug: greenspark
tags:
- Sustainability
- Carbon Offset
- Climate
- Impact
- Carbon Estimation
- Reporting
- ESG
- Fintech
website: https://www.getgreenspark.com/
---
