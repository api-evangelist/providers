---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    error_semantics: documented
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: OData-based REST API for querying SAP BW data, executing BEx queries, and accessing InfoProviders. Supports analytical queries with filtering, aggregation, and hierarchical navigation.
  name: SAP BW OData API
  slug: odata-api
- description: Business Application Programming Interfaces (BAPIs) and Remote Function Call (RFC) interfaces for SAP BW providing access to metadata management, data loading, process chain execution, and administrat
  name: SAP BW BAPI/RFC API
  slug: bapi-api
- description: API for SAP Analysis for Microsoft Office providing programmatic control of analytical workbooks, data source connections, and report automation within Excel and PowerPoint.
  name: SAP Analysis for Office API
  slug: analysis-office-api
- description: SAP Information Access (InA) is the REST/HTTP JSON protocol SAP Analytics Cloud and SAP Analysis for Microsoft Office use to query SAP BW data sources in real time over a live connection. SAP document
  name: SAP BW InA API
  slug: ina-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/sap-bw/a2a/sap-bw-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-bw-a2a.yml
- group: other
  href: https://artifacts.apis.io/sap-bw/hosts/sap-bw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-bw-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-bw/vendors/sap-bw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-bw-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/data-cloud/business-warehouse.html
- group: docs
  title: ''
  type: APIReference
  url: https://help.sap.com/docs/SAP_BW4HANA/107a6e8a38b74ede94c833ca3b7b6f51/4c22135610cc5791e10000000a15822b.html
- group: build
  href: https://artifacts.apis.io/sap-bw/packages/sap-bw-packages.yml
  title: ''
  type: Packages
  url: packages/sap-bw-packages.yml
- group: build
  href: https://artifacts.apis.io/sap-bw/packages/sap-bw-packages.yml
  title: ''
  type: SDKs
  url: packages/sap-bw-packages.yml
- group: agent
  href: https://artifacts.apis.io/sap-bw/well-known/sap-bw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-bw-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sap-bw/well-known/sap-bw-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-bw-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.sap.com/about/trust-center/security/incident-management.html
- group: auth
  href: https://artifacts.apis.io/sap-bw/security/sap-bw-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sap-bw-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.sap.com/about/trust-center/certification-compliance.html
- group: design
  href: https://artifacts.apis.io/sap-bw/conformance/sap-bw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-bw-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sap-bw/authentication/sap-bw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-bw-authentication.yml
- group: design
  href: https://artifacts.apis.io/sap-bw/conventions/sap-bw-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sap-bw-conventions.yml
- group: design
  href: https://artifacts.apis.io/sap-bw/errors/sap-bw-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-bw-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-bw/lifecycle/sap-bw-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sap-bw-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: operate
  title: ''
  type: Deprecation
  url: https://help.sap.com/doc/16e3352bd6c342ec9fb1cd90adb9fbf4/2.0/en-US/SAP_BW4HANA_20_Simplification_List.pdf
- group: operate
  href: https://artifacts.apis.io/sap-bw/changelog/sap-bw-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sap-bw-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sap-bw/llms/sap-bw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-bw-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sap-bw/plans/sap-bw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-bw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-bw/rate-limits/sap-bw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-bw-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-bw/finops/sap-bw-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-bw-finops.yml
- group: auth
  href: https://artifacts.apis.io/sap-bw/security/sap-bw-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-bw-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-bw/security/sap-bw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-bw-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: start
  title: ''
  type: Portal
  url: https://help.sap.com/docs/SAP_BW4HANA
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/SAP_BW4HANA
- group: start
  title: ''
  type: GettingStarted
  url: https://learning.sap.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com/
- group: company
  title: ''
  type: Blog
  url: https://pages.community.sap.com/topics/bw4-hana
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: learn
  title: ''
  type: Training
  url: https://learning.sap.com/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/sap-bw
- group: commercial
  href: https://artifacts.apis.io/sap-bw/terms/sap-bw-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sap-bw-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sap-bw/privacy/sap-bw-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-bw-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sap-bw/compliance/sap-bw-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sap-bw-compliance.yml
- group: other
  href: https://artifacts.apis.io/sap-bw/eligibility/sap-bw-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sap-bw-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sap-bw/ai-preferences/sap-bw-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sap-bw-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sap-bw/data-license/sap-bw-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sap-bw-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: SAP BW's OData, BAPI/RFC and InA interfaces run on each customer's own BW/4HANA system ({sap-bw-host}) and are described only in help.sap.com prose; no OpenAPI, $metadata sample or other contract for BW is published, and a docs-generated contract pulled in SAP Ariba and developers.sap.com operations instead, so it was discarded.
  evidence:
  - status: 200
    url: https://help.sap.com/docs/SAP_BW4HANA
  - status: 200
    url: https://api.sap.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: SAP Business Warehouse (SAP BW) and SAP BW/4HANA provide enterprise data warehousing capabilities with APIs for data extraction, query execution, metadata management, and integration with SAP and non-SAP systems. The platform offers OData services, BAPI/RFC interfaces, and Analysis Office APIs for programmatic access to data warehouse operations.
features:
- description: Centralized data warehousing with support for structured and unstructured data across SAP and non-SAP sources.
  name: Enterprise Data Warehousing
- description: Execute Business Explorer queries programmatically with filtering, hierarchies, and key figure calculations.
  name: BEx Query Execution
- description: Access SAP BW data through standard OData REST services for modern application integration.
  name: OData Query Access
- description: Automate and monitor ETL process chains for scheduled data loading and transformation.
  name: Process Chain Management
- description: Programmatic access to InfoProvider metadata, hierarchies, and data model definitions.
  name: Metadata Services
finops:
- has_sources: false
  method: generated
  name: SAP BW Finops
  primary_unit: request
  service_category: API
  slug: sap-bw-finops
  template: true
image: /assets/icons/sap-bw.png
integrations:
- description: Integration with SAP Analytics Cloud for modern analytics and planning on BW data.
  name: SAP Analytics Cloud
- description: Native HANA optimization for SAP BW/4HANA with in-memory data processing.
  name: SAP HANA
- description: Analysis for Office integration for enterprise reporting directly in Excel.
  name: Microsoft Excel
- description: Data pipeline integration for connecting BW with data lakes and machine learning workloads.
  name: SAP Data Intelligence
layout: provider
modified: '2026-08-29'
name: SAP BW
nav: Providers
network: true
overview: 'SAP BW is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Data Warehousing, Enterprise, ETL, and SAP.


  SAP BW''s developer surface includes API reference, authentication, changelog, developer portal, documentation, getting-started guide, support, and 36 more developer resources.'
plans:
- name: SAP BW Plans Pricing
  plan_count: 0
  slug: sap-bw-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: SAP BW Rate Limits
  slug: sap-bw-rate-limits
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 36.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.0
  coverage:
    artifact_dirs: 28
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 46.5
    discoverability: 69.6
    operational_transparency: 54.8
  previous_composite: 40.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sap-bw/sap-bw-2026-06-20T193419.png
security:
- kind: authentication
  name: SAP BW Authentication
  slug: sap-bw-authentication
  summary_line: http/apiKey/oauth2/mutualTLS · 6 schemes
- kind: domain-security
  name: SAP BW Domain Security
  slug: sap-bw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP BW Vulnerability Disclosure
  slug: sap-bw-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SAP BW Trust Center
  slug: sap-bw-trust-center
  summary_line: SOC 1, SOC 2, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO 22301, ISO 9001, PCI DSS, FedRAMP, CSA STAR, TISAX, BSI C5, IRAP, ENS, GDPR
slug: sap-bw
tags:
- Business Intelligence
- Data Warehousing
- Enterprise
- ETL
- SAP
use_cases:
- description: Build enterprise reports and dashboards connecting to SAP BW data through OData and BAPI interfaces.
  name: Enterprise Reporting
- description: Extract and load data between SAP BW and external systems using API-based integration.
  name: Data Integration
- description: Automate data warehouse loading processes with API-triggered process chain execution.
  name: Automated ETL Workflows
- description: Enable business users to access BW data through Analysis for Office API integrations.
  name: Self-Service Analytics
website: https://www.sap.com/products/data-cloud/business-warehouse.html
---
