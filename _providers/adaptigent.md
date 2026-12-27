---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Adaptive Integration Fabric (formerly Ivory Suite) enables enterprises to rapidly expose IBM z/OS and z/VSE mainframe applications as REST or SOAP web services without programming. Using the Fabri
  name: Adaptive Integration Fabric API
  slug: adaptive-integration-fabric
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/adaptigent/plans/adaptigent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptigent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adaptigent/rate-limits/adaptigent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptigent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adaptigent/finops/adaptigent-finops.yml
  title: ''
  type: FinOps
  url: finops/adaptigent-finops.yml
- group: auth
  href: https://artifacts.apis.io/adaptigent/security/adaptigent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptigent-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adaptigent
- group: company
  title: ''
  type: Website
  url: https://www.adaptigent.com
- group: start
  title: ''
  type: Portal
  url: https://www.adaptigent.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adaptigent.com/resources/pricing/
- group: company
  title: ''
  type: Partners
  url: https://www.adaptigent.com/about/partners/
- group: company
  title: ''
  type: Blog
  url: https://www.adaptigent.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.adaptigent.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaptigent.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaptigent.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://gtsoftware2.zendesk.com/
- group: agent
  href: https://artifacts.apis.io/adaptigent/llms/adaptigent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptigent-llms.txt
- group: operate
  href: https://artifacts.apis.io/adaptigent/changelog/adaptigent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adaptigent-changelog.yml
- group: design
  href: https://artifacts.apis.io/adaptigent/lifecycle/adaptigent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adaptigent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adaptigent/conformance/adaptigent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptigent-conformance.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.adaptigent.com/about/partners/
- group: commercial
  href: https://artifacts.apis.io/adaptigent/terms/adaptigent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adaptigent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adaptigent/privacy/adaptigent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptigent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adaptigent/eligibility/adaptigent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adaptigent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adaptigent/data-license/adaptigent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adaptigent-data-license.yml
created: '2025-03-01'
description: Adaptigent (formerly GT Software) is a technology company founded in 1982 that specializes in mainframe integration and API enablement solutions. Their flagship product, Adaptive Integration Fabric (formerly Ivory Suite), empowers enterprises to expose legacy mainframe systems as modern REST and SOAP APIs without writing any code. Using a patented no-code, drag-and-drop environment, the platform enables integration of IBM z/OS and z/VSE mainframe applications with modern distributed systems, supporting both inbound and outbound integration flows in real time. Adaptigent serves industries including finance, government, manufacturing, and healthcare, offering a usage-based subscription pricing model.
features:
- description: Patented drag-and-drop visual environment enables non-programmers to create sophisticated REST and SOAP APIs from mainframe applications without writing any code.
  name: No-Code API Development
- description: Supports bidirectional integration flows — modern applications can call mainframe services via API, and COBOL/PL/I mainframe programs can make outbound calls to external REST or SOAP services.
  name: Inbound And Outbound Integration
- description: Provides real-time access to legacy data sources and transaction systems, enabling modern applications to consume mainframe data instantly without batch processing.
  name: Real-Time Mainframe Data Access
- description: Natively supports IBM z/OS and z/VSE mainframe platforms, enabling REST API enablement for COBOL and PL/I programs on these systems.
  name: IBM z/OS And z/VSE Support
- description: Automatically generates industry-standard REST and SOAP web service endpoints from mainframe subroutines and programs, with no additional MIPS usage.
  name: REST And SOAP API Generation
- description: Flexible pricing model based on actual resource consumption, allowing organizations to scale integration usage without fixed licensing fees.
  name: Usage-Based Subscription Pricing
- description: Available on Red Hat Marketplace, enabling enterprise customers to deploy and manage Adaptive Integration Fabric within their Red Hat OpenShift environments.
  name: Red Hat Marketplace Availability
finops:
- has_sources: false
  method: generated
  name: Adaptigent Finops
  primary_unit: request
  service_category: API
  slug: adaptigent-finops
  template: true
image: /assets/icons/adaptigent.png
integrations:
- description: Native integration with IBM z/OS mainframe operating system.
  name: IBM z/OS
- description: Native integration with IBM z/VSE mainframe operating system.
  name: IBM z/VSE
- description: Available on Red Hat Marketplace for deployment in OpenShift environments.
  name: Red Hat OpenShift
- description: Consumes and produces standard REST APIs for integration with modern distributed systems.
  name: REST APIs
- description: Generates SOAP web service endpoints from mainframe programs for compatibility with enterprise service-oriented architecture.
  name: SOAP Web Services
layout: provider
modified: '2026-08-30'
name: Adaptigent
nav: Providers
network: true
overview: 'Adaptigent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mainframe, Integration, API Gateway, Legacy Systems, and Enterprise.


  Adaptigent''s developer surface includes developer portal, pricing, engineering blog, support, changelog, and 18 more developer resources.'
plans:
- name: Adaptigent Plans Pricing
  plan_count: 0
  slug: adaptigent-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Adaptigent Rate Limits
  slug: adaptigent-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 23.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptigent/adaptigent-2026-06-20T164608.png
security:
- kind: domain-security
  name: Adaptigent Domain Security
  slug: adaptigent-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: adaptigent
tags:
- Mainframe
- Integration
- API Gateway
- Legacy Systems
- Enterprise
- No-Code
- Middleware
use_cases:
- description: Enterprises with legacy IBM mainframe systems can expose core business logic and data as modern REST APIs, enabling mobile apps, web applications, and microservices to consume mainframe capabilities.
  name: Mainframe API Modernization
- description: Banks and financial institutions can connect core banking systems on the mainframe to fraud detection services, digital banking platforms, and fintech APIs in real time.
  name: Financial Core System Integration
- description: Government agencies can modernize access to mission-critical legacy systems by exposing them as standard APIs without replacing or re-coding existing mainframe applications.
  name: Government Legacy System Modernization
- description: Manufacturers can link inventory, transportation, and parts systems running on legacy platforms with modern ERP and supply chain management systems through API integration.
  name: Manufacturing Supply Chain Integration
- description: Organizations adopting hybrid cloud strategies can bridge on-premises mainframe data with cloud-based applications and services using Adaptive Integration Fabric as the middleware layer.
  name: Hybrid Cloud Mainframe Connectivity
website: https://www.adaptigent.com
---
