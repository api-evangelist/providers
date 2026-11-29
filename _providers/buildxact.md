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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Buildxact Agentic Access
  operation_count: 13
  slug: buildxact-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- description: Buildxact's webhook surface lets partner and customer integrations receive real-time notifications when events occur inside the construction-management platform — including Estimate Accepted, Lead Cre
  name: Buildxact Webhooks
  slug: buildxact-webhooks
- baseURL: https://api.buildxact.com
  baseurl_source: declared
  description: First-party login and bearer token refresh.
  name: Buildxact Authentication API
  slug: buildxact-authentication-api
- baseURL: https://api.buildxact.com
  baseurl_source: declared
  description: Line items inside an estimate (materials, labor, assemblies).
  name: Buildxact Estimate Items API
  slug: buildxact-estimate-items-api
- baseURL: https://api.buildxact.com
  baseurl_source: declared
  description: Construction estimates — the top-level pricing document for a job.
  name: Buildxact Estimates API
  slug: buildxact-estimates-api
- baseURL: https://api.buildxact.com
  baseurl_source: declared
  description: Tax rates and inclusivity rules applied to estimate totals.
  name: Buildxact Tax Context API
  slug: buildxact-tax-context-api
artifact_total: 27
asyncapis:
- description: Buildxact webhook delivery channel. Subscribers register a target URL inside the Buildxact web app ("My Business > API"), pick the events they want, and verify each payload with a signing secret. Some
  name: Buildxact Webhooks
  slug: buildxact-webhooks-asyncapi
collections:
- collection_type: open
  name: Buildxact Public Authentication API
  slug: open-buildxact-authentication-api
- collection_type: open
  name: Buildxact Public Authentication Estimate Items API
  slug: open-buildxact-estimate-items-api
- collection_type: open
  name: Buildxact Public Authentication Estimates API
  slug: open-buildxact-estimates-api
- collection_type: open
  name: Buildxact Public API
  slug: open-buildxact-public-api
- collection_type: open
  name: Buildxact Public Authentication Tax Context API
  slug: open-buildxact-tax-context-api
common:
- group: commercial
  href: https://artifacts.apis.io/buildxact/plans/buildxact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildxact-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/buildxact/overview
- group: operate
  href: https://artifacts.apis.io/buildxact/rate-limits/buildxact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buildxact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buildxact/finops/buildxact-finops.yml
  title: ''
  type: FinOps
  url: finops/buildxact-finops.yml
- group: other
  href: https://artifacts.apis.io/buildxact/capabilities/buildxact-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/buildxact-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/buildxact/agentic-access/buildxact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buildxact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buildxact/security/buildxact-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buildxact-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/buildxact/security/buildxact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildxact-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/buildxact/authentication/buildxact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buildxact-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.buildxact.com
- group: other
  title: ''
  type: AustraliaSite
  url: https://www.buildxact.com/au/
- group: other
  title: ''
  type: USSite
  url: https://www.buildxact.com/us/
- group: other
  title: ''
  type: UKSite
  url: https://www.buildxact.com/uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.buildxact.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.buildxact.com
- group: operate
  title: ''
  type: APIHelpArticle
  url: https://help.buildxact.com/en/articles/4510284-buildxact-application-programming-interface-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buildxact.com/us/pricing/
- group: commercial
  title: ''
  type: Plans
  url: https://help.buildxact.com/en/articles/11559145-which-buildxact-subscription-plan-is-right-for-my-business
- group: build
  title: ''
  type: AccountingIntegrations
  url: https://www.buildxact.com/us/features/construction-accounting-software/
- group: other
  title: ''
  type: BluAI
  url: https://www.buildxact.com/us/features/blu/
- group: other
  title: ''
  type: Company
  url: https://www.buildxact.com/au/company/
- group: company
  title: ''
  type: Blog
  url: https://www.buildxact.com/us/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.buildxact.com/us/contact/
- group: start
  title: ''
  type: Trial
  url: https://www.buildxact.com/us/free-trial/
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/buildxact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Buildxact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buildxact.com/au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buildxact.com/au/privacy-policy/
created: '2026-05-25'
description: Buildxact is a Melbourne, Australia-headquartered construction estimating and project management SaaS for residential builders, remodelers, trade contractors, and building-material suppliers. Founded in 2011, the company operates regional offices in Austin, Texas (North America), and serves customers across Australia, New Zealand, the United Kingdom, the United States, and Canada. The platform spans the full residential job lifecycle — lead capture, digital takeoffs, AI-assisted estimating ("Blu"), customer quoting and e-signatures, supplier/dealer price-list integration, purchase orders, scheduling (Gantt), timesheets, variations/change orders, invoicing, and two-way accounting sync with Xero and QuickBooks Online. Buildxact exposes a public REST API and webhook surface at developer.buildxact.com, available to Merchant and Manufacturer partners as well as customer subscribers, using a Microsoft Azure API Management gateway (Ocp-Apim-Subscription-Key + bearer token). Endpoints
  support OData filtering and sorting, with a separate UAT/staging environment. In 2024, Autodesk announced an agreement to acquire Buildxact, positioning the product as a residential construction front-end alongside Autodesk's broader AEC portfolio.
examples:
- key_count: 3
  name: Buildxact Estimate Accepted Event Example
  slug: buildxact-estimate-accepted-event-example
- key_count: 3
  name: Buildxact List Estimates Example
  slug: buildxact-list-estimates-example
finops:
- has_sources: true
  method: derived
  name: Buildxact Finops
  primary_unit: plan (monthly billing)
  service_category: ''
  slug: buildxact-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buildxact.png
json_schemas:
- name: Buildxact Estimate Item
  property_count: 12
  slug: buildxact-estimate-item
- name: Buildxact Estimate
  property_count: 14
  slug: buildxact-estimate
jsonld:
- class_count: 0
  name: Buildxact Context
  property_count: 5
  slug: buildxact-context
layout: provider
modified: '2026-05-25'
name: Buildxact
nav: Providers
network: true
overview: 'Buildxact publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Webhooks, Authentication API, Estimate Items API, and 2 more. Tagged areas include Construction, Residential Construction, Construction Management, Estimating, and Takeoffs.


  The Buildxact catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Buildxact''s developer surface includes authentication, pricing, engineering blog, GitHub presence, and 24 more developer resources.'
plans:
- name: Buildxact Plans Pricing
  plan_count: 7
  slug: buildxact-plans-pricing
- name: Buildxact Price Estimates
  plan_count: 0
  slug: buildxact-price-estimates
random_paper: 24
rate_limits:
- limit_count: 1
  name: Buildxact Rate Limits
  slug: buildxact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Buildxact — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: buildxact-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Buildxact — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: buildxact-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Buildxact API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 4
  slug: buildxact-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 27.3
    contract_quality: 67.2
    developer_ergonomics: 39.3
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buildxact/buildxact-2026-06-20T173758.png
security:
- kind: authentication
  name: Buildxact Authentication
  slug: buildxact-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Buildxact Domain Security
  slug: buildxact-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Buildxact Vulnerability Disclosure
  slug: buildxact-vulnerability-disclosure
  summary_line: no policy recorded
slug: buildxact
tags:
- Construction
- Residential Construction
- Construction Management
- Estimating
- Takeoffs
- Job Management
- Project Management
- Quoting
- Scheduling
- Purchase Orders
- Invoicing
- Supplier Integration
- Material Pricing
- Builders
- Remodelers
- Trade
- Software-as-a-Service
- Australia
- Autodesk
website: https://www.buildxact.com
---
