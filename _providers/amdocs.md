---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Amdocs Agentic Access
  operation_count: 8
  slug: amdocs-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- description: The Amdocs MarketONE API provides digital BSS capabilities for telecoms, supporting catalog management, order management, customer management, and digital service delivery. REST APIs enable integratio
  name: Amdocs MarketONE API
  slug: amdocs-marketone-api
- description: The Amdocs NetCracker OSS API provides network inventory management, network provisioning, and service assurance capabilities for telecom operators. REST and SOAP APIs support integration with network
  name: Amdocs NetCracker OSS API
  slug: amdocs-netcracker-oss-api
- baseURL: https://api.amdocs-dbs.com
  baseurl_source: declared
  description: Billing and invoice operations
  name: Amdocs Billing API
  slug: amdocs-billing-api
- baseURL: https://api.amdocs-dbs.com
  baseurl_source: declared
  description: Customer account management
  name: Amdocs Customers API
  slug: amdocs-customers-api
- baseURL: https://api.amdocs-dbs.com
  baseurl_source: declared
  description: Product catalog management
  name: Amdocs Products API
  slug: amdocs-products-api
- baseURL: https://api.amdocs-dbs.com
  baseurl_source: declared
  description: Subscription lifecycle management
  name: Amdocs Subscriptions API
  slug: amdocs-subscriptions-api
artifact_total: 104
asyncapis:
- description: The Amdocs connectX BSS Event API delivers real-time event notifications for telecom BSS operations including customer lifecycle events, subscription changes, billing events, and provisioning status u
  name: Amdocs connectX BSS Event API
  slug: amdocs-events-asyncapi
- description: ''
  name: Amdocs Webhooks
  slug: amdocs-webhooks
collections:
- collection_type: open
  name: Amdocs connectX BSS Billing API
  slug: open-amdocs-billing-api
- collection_type: open
  name: Amdocs connectX BSS API
  slug: open-amdocs-connectx
- collection_type: open
  name: Amdocs connectX BSS Billing Customers API
  slug: open-amdocs-customers-api
- collection_type: open
  name: Amdocs connectX BSS Billing Products API
  slug: open-amdocs-products-api
- collection_type: open
  name: Amdocs connectX BSS Billing Subscriptions API
  slug: open-amdocs-subscriptions-api
common:
- group: design
  href: https://artifacts.apis.io/amdocs/rules/amdocs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amdocs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amdocs/rules/amdocs-rules.yml
  title: ''
  type: Spectral
  url: rules/amdocs-rules.yml
- group: design
  href: https://artifacts.apis.io/amdocs/rules/amdocs-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amdocs-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amdocs/rules/amdocs-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amdocs-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amdocs/json-ld/amdocs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amdocs-context.jsonld
- group: design
  href: https://artifacts.apis.io/amdocs/json-ld/amdocs-connectx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amdocs-connectx-context.jsonld
- group: design
  href: https://artifacts.apis.io/amdocs/json-ld/amdocs-amdocs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amdocs-amdocs-context.jsonld
- group: design
  href: https://artifacts.apis.io/amdocs/vocabulary/amdocs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amdocs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amdocs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amdocs/asyncapi/amdocs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amdocs-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/amdocs/asyncapi/amdocs-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/amdocs-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/amdocs/data-model/amdocs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amdocs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amdocs/changelog/amdocs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amdocs-changelog.yml
- group: design
  href: https://artifacts.apis.io/amdocs/conventions/amdocs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amdocs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amdocs/errors/amdocs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amdocs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amdocs/conformance/amdocs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amdocs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amdocs/llms/amdocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amdocs-llms.txt
- group: agent
  href: https://artifacts.apis.io/amdocs/well-known/amdocs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amdocs-well-known.yml
- group: other
  href: https://artifacts.apis.io/amdocs/hosts/amdocs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amdocs-hosts.yml
- group: build
  href: https://artifacts.apis.io/amdocs/integrations/amdocs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amdocs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amdocs/vendors/amdocs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amdocs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amdocs.com/terms-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.amdocs.com/partners/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amdocs.com/terms-conditions/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.amdocs.com/partners/media
- group: company
  title: ''
  type: Blog
  url: https://www.amdocs.com/insights/blog/age-esim
- group: commercial
  href: https://artifacts.apis.io/amdocs/plans/amdocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amdocs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amdocs/rate-limits/amdocs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amdocs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amdocs/finops/amdocs-finops.yml
  title: ''
  type: FinOps
  url: finops/amdocs-finops.yml
- group: other
  href: https://artifacts.apis.io/amdocs/capabilities/amdocs-capability-edges.yml
  title: Amdocs Business Capability Map
  type: CapabilityMap
  url: capabilities/amdocs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amdocs/agentic-access/amdocs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amdocs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amdocs/security/amdocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amdocs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amdocs/authentication/amdocs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amdocs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amdocs/scopes/amdocs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/amdocs-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amdocs
- group: company
  title: ''
  type: Website
  url: https://www.amdocs.com/
- group: start
  title: ''
  type: Portal
  url: https://devportal.amdocs-dbs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.amdocs-dbs.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amdocs-dbs.com/reference/getting-started-with-your-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-amdocs
created: '2026-03-18'
description: Amdocs is a global technology company providing software and services to communications and media companies worldwide. Its connectX platform is a cloud-native SaaS BSS solution for telecom operators covering customer management, billing, provisioning, and subscription lifecycle. Amdocs also provides MarketONE for digital BSS, NetCracker for OSS network management, and an expanding suite of AI-powered telco solutions built on TM Forum Open APIs.
examples:
- key_count: 14
  name: Amdocs Customer Example
  slug: amdocs-customer-example
- key_count: 5
  name: Connectx Address Example
  slug: connectx-address-example
- key_count: 13
  name: Connectx Customer Example
  slug: connectx-customer-example
- key_count: 2
  name: Connectx Customer List Example
  slug: connectx-customer-list-example
- key_count: 7
  name: Connectx Customer Request Example
  slug: connectx-customer-request-example
- key_count: 4
  name: Connectx Customer Update Example
  slug: connectx-customer-update-example
- key_count: 10
  name: Connectx Invoice Example
  slug: connectx-invoice-example
- key_count: 4
  name: Connectx Invoice Line Item Example
  slug: connectx-invoice-line-item-example
- key_count: 2
  name: Connectx Invoice List Example
  slug: connectx-invoice-list-example
- key_count: 4
  name: Connectx Pagination Example
  slug: connectx-pagination-example
- key_count: 8
  name: Connectx Product Example
  slug: connectx-product-example
- key_count: 1
  name: Connectx Product List Example
  slug: connectx-product-list-example
- key_count: 10
  name: Connectx Subscription Example
  slug: connectx-subscription-example
- key_count: 1
  name: Connectx Subscription List Example
  slug: connectx-subscription-list-example
- key_count: 3
  name: Connectx Subscription Request Example
  slug: connectx-subscription-request-example
features:
- description: All connectX APIs comply with TM Forum Open API standards, enabling fast integration with third-party systems and reducing customization requirements.
  name: TM Forum Open API Compliance
- description: GenAI-powered platform capabilities including AI-driven customer journeys, predictive analytics, and automated decision making for telco operations.
  name: AI-Native Capabilities
- description: Serverless microservices architecture deployed on AWS providing elastic scalability, local data residency compliance, and rapid deployment for MVNOs and telcos.
  name: Cloud-Native SaaS Architecture
- description: Built-in eSIM lifecycle management enabling telcos and MVNOs to support digital SIM provisioning without physical SIM cards.
  name: eSIM Management
- description: Pre-built customer journeys spanning mobile apps, web self-service, and multi-channel support for consumer and business segments.
  name: Omnichannel Customer Experience
- description: End-to-end MVNO and MVNE capabilities including wireless prepaid, postpaid, and B2C solutions with rapid market launch support.
  name: MVNO and MVNE Support
- description: Flexible product catalog management for bundling connectivity with digital services, plus end-to-end order management across consumer, business, and enterprise segments.
  name: Catalog and Order Management
- description: Converged billing, revenue assurance, and monetization capabilities supporting current and emerging revenue models including subscription and usage-based billing.
  name: Revenue Management
finops:
- has_sources: true
  method: generated
  name: Amdocs Finops
  primary_unit: ''
  service_category: Telecom Software
  slug: amdocs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amdocs.png
integrations:
- description: connectX is powered by Amazon Web Services providing cloud infrastructure, elastic scalability, and global reach.
  name: AWS
- description: Full compliance with TM Forum Open API standards enabling plug-and-play integration with ecosystem partners and third-party systems.
  name: TM Forum Open APIs
- description: Customer Engagement Platform partnership with Microsoft for AI-driven customer interactions and analytics.
  name: Microsoft
- description: Integration with multi-vendor network management systems and OSS platforms via NetCracker APIs.
  name: Network Management Systems
json_schemas:
- name: CustomerList
  property_count: 2
  slug: amdocs-customer-list
- name: CustomerRequest
  property_count: 7
  slug: amdocs-customer-request
- name: Amdocs Customer
  property_count: 14
  slug: amdocs-customer
- name: CustomerUpdate
  property_count: 4
  slug: amdocs-customer-update
- name: InvoiceList
  property_count: 2
  slug: amdocs-invoice-list
- name: ProductList
  property_count: 1
  slug: amdocs-product-list
- name: SubscriptionList
  property_count: 1
  slug: amdocs-subscription-list
- name: SubscriptionRequest
  property_count: 3
  slug: amdocs-subscription-request
- name: Subscription
  property_count: 10
  slug: amdocs-subscription
- name: Address
  property_count: 5
  slug: connectx-address
- name: CustomerList
  property_count: 2
  slug: connectx-customer-list
- name: CustomerRequest
  property_count: 7
  slug: connectx-customer-request
- name: Customer
  property_count: 13
  slug: connectx-customer
- name: CustomerUpdate
  property_count: 4
  slug: connectx-customer-update
- name: InvoiceLineItem
  property_count: 4
  slug: connectx-invoice-line-item
- name: InvoiceList
  property_count: 2
  slug: connectx-invoice-list
- name: Invoice
  property_count: 10
  slug: connectx-invoice
- name: Pagination
  property_count: 4
  slug: connectx-pagination
- name: ProductList
  property_count: 1
  slug: connectx-product-list
- name: Product
  property_count: 8
  slug: connectx-product
- name: SubscriptionList
  property_count: 1
  slug: connectx-subscription-list
- name: SubscriptionRequest
  property_count: 3
  slug: connectx-subscription-request
- name: Subscription
  property_count: 10
  slug: connectx-subscription
json_structures:
- name: Amdocs Customer Structure
  property_count: 14
  slug: amdocs-customer-structure
- name: Connectx Address Structure
  property_count: 5
  slug: connectx-address-structure
- name: Connectx Customer List Structure
  property_count: 2
  slug: connectx-customer-list-structure
- name: Connectx Customer Request Structure
  property_count: 7
  slug: connectx-customer-request-structure
- name: Connectx Customer Structure
  property_count: 13
  slug: connectx-customer-structure
- name: Connectx Customer Update Structure
  property_count: 4
  slug: connectx-customer-update-structure
- name: Connectx Invoice Line Item Structure
  property_count: 4
  slug: connectx-invoice-line-item-structure
- name: Connectx Invoice List Structure
  property_count: 2
  slug: connectx-invoice-list-structure
- name: Connectx Invoice Structure
  property_count: 10
  slug: connectx-invoice-structure
- name: Connectx Pagination Structure
  property_count: 4
  slug: connectx-pagination-structure
- name: Connectx Product List Structure
  property_count: 1
  slug: connectx-product-list-structure
- name: Connectx Product Structure
  property_count: 8
  slug: connectx-product-structure
- name: Connectx Subscription List Structure
  property_count: 1
  slug: connectx-subscription-list-structure
- name: Connectx Subscription Request Structure
  property_count: 3
  slug: connectx-subscription-request-structure
- name: Connectx Subscription Structure
  property_count: 10
  slug: connectx-subscription-structure
jsonld:
- class_count: 4
  name: Amdocs Amdocs Context
  property_count: 11
  slug: amdocs-amdocs-context
- class_count: 18
  name: Amdocs Connectx Context
  property_count: 42
  slug: amdocs-connectx-context
- class_count: 0
  name: Amdocs Context
  property_count: 5
  slug: amdocs-context
layout: provider
modified: '2026-05-19'
name: Amdocs
nav: Providers
network: true
overview: 'Amdocs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing API, Customers API, Products API, and 3 more. Tagged areas include Telecommunications, BSS, OSS, Billing, and Customer Management.


  The Amdocs catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 3 JSON-LD contexts, and 4 Spectral governance rulesets.


  Amdocs'' developer surface includes changelog, engineering blog, authentication, developer portal, documentation, getting-started guide, and 34 more developer resources.'
plans:
- name: Amdocs Plans Pricing
  plan_count: 1
  slug: amdocs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Amdocs Rate Limits
  slug: amdocs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Amdocs — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: amdocs-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amdocs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amdocs-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amdocs API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amdocs-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amdocs API Rules
  rule_count: 27
  severity_counts:
    error: 12
    hint: 0
    info: 4
    warn: 11
  slug: amdocs-spectral-rules
scopes:
- name: Amdocs Scopes
  scope_count: 4
  slug: amdocs-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 20.4
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.35
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 69.6
    developer_ergonomics: 47.1
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amdocs/amdocs-2026-06-20T171859.png
security:
- kind: authentication
  name: Amdocs Authentication
  slug: amdocs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Amdocs Domain Security
  slug: amdocs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: amdocs-list-and-manage-customers
  slug: amdocs-list-and-manage-customers
  url: https://artifacts.apis.io/amdocs/skills/amdocs-list-and-manage-customers.md
- name: amdocs-subscriptions-list-and-create
  slug: amdocs-subscriptions-list-and-create
  url: https://artifacts.apis.io/amdocs/skills/amdocs-subscriptions-list-and-create.md
slug: amdocs
solutions:
- description: All-in-one SaaS BSS platform for telcos and MVNOs with AI-powered customer management, billing, and monetization capabilities.
  name: connectX
- description: Digital BSS platform for managing and monetizing subscriptions with integrated digital partners and omnichannel delivery.
  name: MarketONE
- description: Telco cloud transformation solutions for 5G, fiber, and IoT network deployment and optimization.
  name: Amdocs Networks
- description: Mobile wallet and financial services enablement for telco operators entering digital banking and fintech markets.
  name: Digital Financial Services Platform
tags:
- Telecommunications
- BSS
- OSS
- Billing
- Customer Management
- MVNO
- 5G
- Software-as-a-Service
- Real-Time
- Subscription Billing
use_cases:
- description: Rapidly launch new MVNO brands with pre-integrated telco-in-a-box capabilities including customer management, billing, and digital channels.
  name: MVNO Launch
- description: Migrate from legacy BSS to cloud-native SaaS BSS with TM Forum Open API compliance and pre-built integrations for telco digital transformation.
  name: BSS Digital Transformation
- description: Launch and monetize 5G services with flexible catalog management, usage-based billing, and analytics for network slicing and IoT.
  name: 5G Monetization
- description: Deploy omnichannel self-service portals and mobile apps with pre-built customer journeys for account management, plan changes, and billing.
  name: Customer Self-Service
- description: Launch fully customizable mobile plans enabling subscribers to configure data, calls, texts, and plan length via AI-powered apps.
  name: Gen Z Mobile Services
- description: Manage IoT connectivity, device onboarding, and usage-based billing for enterprise IoT deployments across telecom networks.
  name: IoT Service Management
website: https://www.amdocs.com/
---
