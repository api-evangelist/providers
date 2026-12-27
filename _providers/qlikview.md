---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Server-side API for managing QlikView Server operations, documents, and sessions.
  name: QlikView Server API
  slug: qlikview-server-api
- description: SOAP-based API for QlikView management and administration tasks.
  name: QlikView Management API (QMS API)
  slug: qlikview-management-api-qms-api
- description: Web-based API for QlikView AccessPoint portal functionality.
  name: QlikView AccessPoint API
  slug: qlikview-accesspoint-api
- description: API for integrating QlikView objects into web applications and portals.
  name: QlikView Workbench API
  slug: qlikview-workbench-api
- description: COM-based API for creating custom objects and extensions in QlikView.
  name: QlikView Plugin API
  slug: qlikview-plugin-api
- description: ActiveX/COM API for automating QlikView Desktop operations.
  name: QlikView OCX API (Automation API)
  slug: qlikview-ocx-api-automation-api
- description: The Qlik data eXchange (QVX) SDK enables developers to build custom connectors for integrating external data sources into QlikView, using a high-performance file and stream format for data input.
  name: QlikView QVX SDK API
  slug: qlikview-qvx-sdk-api
- description: JavaScript API library for building websites containing QlikView content and for developing custom extension objects that extend QlikView visualization capabilities.
  name: QlikView JavaScript API
  slug: qlikview-javascript-api
- description: Authentication API providing Custom Ticket Exchange (CTE) for secure single sign-on access to QlikView Server, allowing third-party systems to request authentication tokens on behalf of users.
  name: QlikView Authentication API (Ticket API)
  slug: qlikview-authentication-api-ticket-api
- description: API interface for the QlikView Distribution Service, providing programmatic access to document distribution, task management, and scheduled reload operations including External Document Exchange (EDX)
  name: QlikView Distribution Service API (IQDS)
  slug: qlikview-distribution-service-api-iqds
artifact_total: 36
common:
- group: commercial
  href: https://artifacts.apis.io/qlikview/plans/qlikview-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlikview-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qlikview/rate-limits/qlikview-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qlikview-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qlikview/finops/qlikview-finops.yml
  title: ''
  type: FinOps
  url: finops/qlikview-finops.yml
- group: auth
  href: https://artifacts.apis.io/qlikview/security/qlikview-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qlikview-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qlikview/security/qlikview-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlikview-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://help.qlik.com/en-US/qlikview-developer/
- group: docs
  title: ''
  type: APIReference
  url: https://help.qlik.com/en-US/qlikview-developer/September2025/Subsystems/QMSAPIref/Content/Home.htm
- group: operate
  title: ''
  type: Support
  url: https://community.qlik.com/
- group: learn
  title: ''
  type: Training
  url: https://www.qlik.com/us/services/training
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qlik.com/us/pricing
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://community.qlik.com/t5/Release-Notes/tkb-p/ReleaseNotes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qlik-oss
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qlik.dev/
- group: company
  title: ''
  type: Website
  url: https://www.qlik.com/us/products/qlikview
- group: docs
  title: ''
  type: Documentation
  url: https://help.qlik.com/en-US/qlikview/September2025/Content/QV_HelpSites/Home.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://help.qlik.com/en-US/qlikview-developer/September2025/Content/QV_HelpSites/APIsAndSDKs.htm
- group: company
  title: ''
  type: Blog
  url: https://www.qlik.com/us/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qlik.com/us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qlik.com/us/legal/privacy-and-cookie-notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.qlik.com/us/trust
- group: auth
  href: https://artifacts.apis.io/qlikview/security/qlikview-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/qlikview-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qlikview/security/qlikview-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qlikview-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/qlikview/packages/qlikview-packages.yml
  title: ''
  type: Packages
  url: packages/qlikview-packages.yml
- group: build
  href: https://artifacts.apis.io/qlikview/packages/qlikview-packages.yml
  title: ''
  type: SDKs
  url: packages/qlikview-packages.yml
- group: auth
  href: https://artifacts.apis.io/qlikview/authentication/qlikview-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qlikview-authentication.yml
- group: design
  href: https://artifacts.apis.io/qlikview/conventions/qlikview-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qlikview-conventions.yml
- group: design
  href: https://artifacts.apis.io/qlikview/conformance/qlikview-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qlikview-conformance.yml
- group: design
  href: https://artifacts.apis.io/qlikview/lifecycle/qlikview-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qlikview-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qlikview/lifecycle/qlikview-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qlikview-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qlikview/changelog/qlikview-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qlikview-changelog.yml
- group: design
  href: https://artifacts.apis.io/qlikview/components/qlikview-components.yml
  title: ''
  type: Components
  url: components/qlikview-components.yml
- group: agent
  href: https://artifacts.apis.io/qlikview/llms/qlikview-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qlikview-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://help.qlik.com/en-US/connectors/Content/Connectors_Home/Home.htm
- group: commercial
  href: https://artifacts.apis.io/qlikview/terms/qlikview-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qlikview-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qlikview/privacy/qlikview-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qlikview-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qlikview/compliance/qlikview-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qlikview-compliance.yml
- group: other
  href: https://artifacts.apis.io/qlikview/eligibility/qlikview-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qlikview-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qlikview/ai-preferences/qlikview-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qlikview-ai-preferences.yml
created: '2024-01-01'
description: 'QlikView is Qlik''s guided-analytics platform for business intelligence and data visualization, installed and run on the customer''s own Windows servers rather than consumed as a hosted service. Its patented associative in-memory engine lets users explore relationships across data sets, and its developer surface is a set of on-premises APIs and SDKs: the SOAP-based QlikView Management Service (QMS) API for administration, task and document distribution, the Ticket API for custom single sign-on, the AJAX/Qva JavaScript API and Workbench ASP.NET controls for embedding, and COM/OCX plus the QVX SDK for automation and custom data connectors. Still shipping - 12.100 (September 2025) is supported to 2027-09-30.'
features:
- description: Explore data relationships dynamically with QlikView's patented associative engine.
  name: Associative Data Model
- description: Fast analytics with in-memory data compression and calculation.
  name: In-Memory Processing
- description: Build guided analytics applications with interactive dashboards and drill-down capabilities.
  name: Guided Analytics
- description: Rich set of chart types and visualization objects for data exploration and presentation.
  name: Data Visualization
- description: Extend QlikView with custom objects, connectors, and plugins using the Plugin and QVX APIs.
  name: Custom Extensions
- description: Web-based access to QlikView documents through the AJAX Zero Footprint Client.
  name: AJAX Client
- description: Schedule and distribute QlikView documents and reports via the Distribution Service.
  name: Document Distribution
- description: Integrate single sign-on with custom authentication systems using the Ticket API.
  name: Custom Ticket Authentication
finops:
- has_sources: true
  method: derived
  name: QlikView Finops
  primary_unit: 10 users, billed annually
  service_category: ''
  slug: qlikview-finops
  template: false
image: https://www.qlik.com/us/-/media/images/qlik/global/qlik-logo-2x.png
integrations:
- description: Migrate and extend QlikView applications to the modern Qlik Sense platform.
  name: Qlik Sense
- description: Connect to SQL Server, Oracle, MySQL, PostgreSQL and other relational databases.
  name: SQL Databases
- description: Extract and visualize SAP data with native SAP connectors.
  name: SAP
- description: Integrate with Salesforce CRM data for sales analytics and reporting.
  name: Salesforce
- description: Authenticate users and manage access through Active Directory integration.
  name: Active Directory
layout: provider
modified: '2026-08-29'
name: QlikView
nav: Providers
network: true
overview: 'QlikView is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Business Intelligence, Dashboards, Data Discovery, and Data Visualization.


  QlikView''s developer surface includes developer portal, API reference, support, training material, pricing, release notes, documentation, and 31 more developer resources.'
plans:
- name: QlikView Plans Pricing
  plan_count: 4
  slug: qlikview-plans-pricing
- name: QlikView Price Estimates
  plan_count: 0
  slug: qlikview-price-estimates
random_paper: 36
rate_limits:
- limit_count: 0
  name: QlikView Rate Limits
  slug: qlikview-rate-limits
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 44.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.93
  coverage:
    artifact_dirs: 26
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 47.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qlikview/qlikview-2026-06-20T192347.png
security:
- kind: authentication
  name: QlikView Authentication
  slug: qlikview-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: QlikView Domain Security
  slug: qlikview-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: QlikView Vulnerability Disclosure
  slug: qlikview-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: QlikView Trust Center
  slug: qlikview-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2019, ISO/IEC 42001:2023, SOC 1, SOC 2 + HITRUST CSF, SOC 3, HIPAA, TISAX, IRAP, Cyber Essentials, Cyber Essentials Plus, UK G-Cloud v14, CASA Tier 3, C5 (German BSI)
slug: qlikview
tags:
- Analytics
- Business Intelligence
- Dashboards
- Data Discovery
- Data Visualization
- Embedded Analytics
- On-Premises
- SOAP
- Guided Analytics
- Reporting
use_cases:
- description: Build interactive BI dashboards for sales, finance, and operations analytics.
  name: Business Intelligence Dashboards
- description: Embed QlikView analytics objects into existing web applications and portals.
  name: Embedded Analytics
- description: Schedule and distribute data-driven reports to stakeholders across the organization.
  name: Automated Reporting
- description: Enable self-service data discovery and exploration for business users.
  name: Data Discovery
- description: Build custom connectors to integrate QlikView with proprietary data sources.
  name: Custom Data Connectors
website: https://www.qlik.com/us/products/qlikview
---
