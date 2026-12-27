---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 48.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Redox's modern FHIR API for exchanging clinical and administrative healthcare data across the Redox network using HL7 FHIR resources and notifications, authenticated with OAuth2.
  name: Redox FHIR API
  slug: redox-fhir-api
- description: Redox's legacy event-based Data Model API (Redox Messages) for exchanging structured healthcare data across the network via JSON message payloads.
  name: Redox Data Model API
  slug: redox-data-model-api
- description: The Redox Platform API for managing organizations, sources, destinations, and platform settings via user-level API keys.
  name: Redox Platform API
  slug: redox-platform-api
- description: The Redox FHIR R4 API exposes HL7 FHIR R4 resources for healthcare data exchange between connected systems, supporting FHIR notifications, queries, and writeback messages over an OAuth 2.0-secured bas
  name: Redox FHIR R4 API
  slug: redox-fhir-r4-api
- description: 'redox-hl7-v2 is Redox''s open-source JavaScript library for parsing and generating HL7 v2 messages, useful for teams integrating with legacy hospital interfaces or building tools that bridge HL7v2 and '
  name: Redox HL7 v2 Library
  slug: redox-hl7-v2-library
artifact_total: 58
asyncapis:
- description: ''
  name: Redox Webhooks
  slug: redox-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/redox/security/redox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redox/security/redox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redox-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.redoxengine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redoxengine.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.redoxengine.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redoxengine.com/basics/
- group: company
  title: ''
  type: Blog
  url: https://redoxengine.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RedoxEngine
- group: commercial
  title: ''
  type: Pricing
  url: https://redoxengine.com/forms/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.redoxengine.com/#/signup/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redoxengine.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://redoxengine.com/platform-security/
- group: auth
  title: ''
  type: Security
  url: https://docs.redoxengine.com/security/responsible-disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://redoxengine.com/platform-security/
- group: auth
  href: https://artifacts.apis.io/redox/authentication/redox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redox/scopes/redox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/redox-scopes.yml
- group: agent
  href: https://artifacts.apis.io/redox/well-known/redox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redox-well-known.yml
- group: design
  href: https://artifacts.apis.io/redox/conformance/redox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redox-conformance.yml
- group: design
  href: https://artifacts.apis.io/redox/lifecycle/redox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/redox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/redox/conventions/redox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redox-conventions.yml
- group: build
  href: https://artifacts.apis.io/redox/packages/redox-packages.yml
  title: ''
  type: Packages
  url: packages/redox-packages.yml
- group: build
  href: https://artifacts.apis.io/redox/packages/redox-packages.yml
  title: ''
  type: SDKs
  url: packages/redox-packages.yml
- group: agent
  href: https://artifacts.apis.io/redox/llms/redox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redox-llms.txt
- group: agent
  href: https://artifacts.apis.io/redox/mcp/redox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/redox-mcp.yml
- group: operate
  href: https://artifacts.apis.io/redox/rate-limits/redox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redox-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/redox/errors/redox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redox-problem-types.yml
- group: start
  href: https://artifacts.apis.io/redox/sandbox/redox-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/redox-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/redox/changelog/redox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redox-changelog.yml
- group: design
  href: https://artifacts.apis.io/redox/asyncapi/redox-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/redox-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/redox/plans/redox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redox-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redoxengine.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redoxengine.com/legal/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/redox/security/redox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redoxengine.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.redoxengine.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redoxengine.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redoxengine.com/quickstart-for-redox/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redoxengine.com/basics/what-is-redox/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.redoxengine.com/api-reference/redox-data-model-api/authenticate-an-oauth-api-key/
- group: start
  title: ''
  type: Console
  url: https://dashboard.redoxengine.com
- group: start
  title: ''
  type: Sandbox
  url: https://docs.redoxengine.com/quickstart-for-redox/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redoxengine.com/contact/
- group: start
  title: ''
  type: Signup
  url: https://www.redoxengine.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://docs.redoxengine.com/troubleshooting/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redoxengine.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://redoxengine.com/blog/category/changelog/
- group: auth
  title: ''
  type: Security
  url: https://docs.redoxengine.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.redoxengine.com/trust/
- group: company
  title: ''
  type: Blog
  url: https://www.redoxengine.com/blog/
- group: other
  title: ''
  type: Customers
  url: https://www.redoxengine.com/customers/
- group: company
  title: ''
  type: Partners
  url: https://www.redoxengine.com/partners/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redox-inc-
- group: other
  title: ''
  type: X
  url: https://x.com/RedoxEngine
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/RedoxEngine
- group: auth
  href: https://artifacts.apis.io/redox/security/redox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/redox/terms/redox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redox/privacy/redox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redox/compliance/redox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/redox-compliance.yml
- group: other
  href: https://artifacts.apis.io/redox/eligibility/redox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/redox/ai-preferences/redox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/redox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/redox/data-license/redox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redox-data-license.yml
created: '2026-07-17'
description: Redox is a healthcare data interoperability platform, founded in 2014 and headquartered in Madison, Wisconsin, that enables secure, real-time exchange of clinical and administrative data across the healthcare ecosystem. Through a single API and a network of 100+ EHR connections and 12,000+ connected healthcare organizations, Redox lets digital health vendors, providers, payers, EHRs, and life-sciences companies integrate once and reach the entire network. The platform offers a modern FHIR API, the legacy Redox Data Model (Redox Messages) event-based API, and a Platform API for managing organizations, sources, and destinations. Redox is HITRUST r2 and SOC 2 Type 2 certified and HIPAA, GDPR, and CCPA aligned, processing tens of billions of healthcare transactions annually.
features:
- description: Universal translation across HL7v2, CDA, X12, DICOM, and HL7 FHIR R4 so vendors write one integration and reach any connected EHR or network.
  name: Healthcare Data Normalization
- description: Pre-built connectivity to Epic, Oracle Health/Cerner, MEDITECH, Athenahealth, eClinicalWorks, NextGen, Allscripts/Veradigm, and dozens of other EHRs.
  name: 100+ EHR Connections
- description: Integrated access to Carequality, CommonWell, TEFCA, DirectTrust, and other clinical exchange networks through a single Redox connection.
  name: Clinical Network Onramps
- description: Redox EMPI powered by Verato links patient records across disparate sources to support longitudinal patient views and matching.
  name: Patient Identity (EMPI)
- description: Direct ingestion onramps into AWS, Microsoft Azure, Google Cloud, Databricks, and Snowflake for analytics, ML, and warehouse use cases.
  name: Cloud Connectivity
- description: Filters (allow/block rules), translation sets (value mappings), and config modifiers let teams customize processing logic without code deploys.
  name: Data Operations
- description: Event subscriptions and conditional routing govern how and when data moves across the connected ecosystem.
  name: Subscriptions and Orchestration
- description: Real-time message streaming plus bulk and batch delivery modes to fit both transactional and analytics workloads.
  name: Bulk and Real-Time Delivery
- description: Development, staging, and production environments with promotion workflows for safe configuration rollout.
  name: Environments and Promotions
- description: HITRUST r2 certified on AWS and GCP and SOC 2 Type 2 compliant security posture across the platform.
  name: HITRUST and SOC 2
finops:
- has_sources: true
  method: derived
  name: Redox Finops
  primary_unit: ''
  service_category: ''
  slug: redox-finops
  template: true
image: https://redoxengine.com/wp-content/uploads/2023/01/redox-logo.png
integrations:
- description: Bi-directional connectivity to Epic EHR for clinical, ADT, scheduling, orders, and results workflows.
  name: Epic
- description: Connection to Oracle Health Millennium for FHIR, HL7v2, and Data Model traffic.
  name: Oracle Health (Cerner)
- description: Integration with MEDITECH Expanse and MAGIC for ambulatory and acute care data exchange.
  name: MEDITECH
- description: Connectivity to athenaOne for ambulatory and revenue-cycle workflows.
  name: Athenahealth
- description: Integration with eClinicalWorks ambulatory EHR.
  name: eClinicalWorks
- description: Connection to NextGen ambulatory EHR.
  name: NextGen Healthcare
- description: Integration with Veradigm/Allscripts ambulatory and acute EHRs.
  name: Allscripts (Veradigm)
- description: Onramp to the Carequality national interoperability framework for document and FHIR exchange.
  name: Carequality
- description: Onramp to the CommonWell network for cross-vendor patient record exchange.
  name: CommonWell Health Alliance
- description: Connectivity to the Trusted Exchange Framework and Common Agreement (TEFCA) network.
  name: TEFCA
- description: Secure Direct messaging through the DirectTrust network.
  name: DirectTrust
- description: Redox EMPI powered by Verato for enterprise master patient indexing and identity resolution.
  name: Verato EMPI
- description: IMO codeset normalization for diagnosis and procedure terminology.
  name: IMO
- description: Direct cloud connectivity into Amazon Web Services accounts and AWS Marketplace listing.
  name: AWS
- description: Cloud connectivity into Microsoft Azure and Azure Marketplace listing.
  name: Microsoft Azure
- description: Cloud connectivity into Google Cloud Platform and GCP Marketplace listing.
  name: Google Cloud
- description: Native onramp into Snowflake for clinical data warehousing.
  name: Snowflake
- description: Native onramp into Databricks for healthcare lakehouse and AI workloads.
  name: Databricks
layout: provider
mcp_servers:
- description: 'Redox MCP server: an open, model-agnostic gateway for managing, configuring, monitoring, and automating a Redox organization (built on the Redox Platform API) via any MCP-compatible AI client (Claude,'
  name: Redox MCP Server
  slug: redox
modified: '2026-08-14'
name: Redox
nav: Providers
network: true
overview: 'Redox is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Interoperability, FHIR, and Electronic Health Records.


  The Redox catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Redox''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 54 more developer resources.'
plans:
- name: Redox Plans Pricing
  plan_count: 1
  slug: redox-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Redox Rate Limits
  slug: redox-rate-limits
scopes:
- name: Redox Scopes
  scope_count: 3
  slug: redox-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 12.1
      score: 42.1
      weight: 0.15
    base: 55.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.73
  coverage:
    artifact_dirs: 31
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 71.7
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/redox/redox-2026-06-20T192731.png
security:
- kind: authentication
  name: Redox Authentication
  slug: redox-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Redox Domain Security
  slug: redox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Redox Vulnerability Disclosure
  slug: redox-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Redox Trust Center
  slug: redox-trust-center
  summary_line: HITRUST r2, SOC 2 Type 2
slug: redox
solutions:
- description: Connect digital health products to providers and payers, integrate with EHR systems, and access clinical networks through a single API.
  name: Vendors
- description: Real-time data exchange for discharge coordination, infection risk detection, capacity management, registry submission, payer data exchange, lab order routing, and EHR migration.
  name: Providers
- description: HEDIS reporting, member data standardization, care gap identification, and prior authorization workflows powered by provider-sourced clinical data.
  name: Payers
- description: EHR vendors expose modern API surfaces to their ecosystems through Redox-mediated integration tooling.
  name: EHRs
- description: Real-world data acquisition, clinical trial recruitment, and post-market surveillance built on top of normalized healthcare data.
  name: Life Sciences
tags:
- Company
- Healthcare
- Interoperability
- FHIR
- Electronic Health Records
- Health Data
- Integration
- HL7
- Digital Health
- Healthcare API
use_cases:
- description: Digital health startups embed Redox to reach hospital and clinic EHRs without building one-off interfaces per customer.
  name: Digital Health EHR Integration
- description: Patient-facing apps pull longitudinal records over FHIR and write encounter data back to provider EHRs.
  name: Patient Access and Engagement
- description: Providers exchange ADT, discharge, and referral messages with downstream partners in real time.
  name: Care Coordination and Discharge
- description: Aggregate clinical data across networks for registry submission, public health reporting, and population analytics.
  name: Population Health and Registries
- description: Payers run prior authorization, HEDIS reporting, member data standardization, and care-gap workflows on top of Redox-mediated provider data.
  name: Payer Data Exchange
- description: Labs and diagnostic vendors route orders and results bi-directionally across EHRs through standardized event types.
  name: Lab Order and Result Routing
- description: Device manufacturers stream telemetry and observations into EHR charts via the same integration surface.
  name: Medical Device Data Capture
- description: Health systems lift-and-shift between EHRs by replaying historical data through Redox during cutover.
  name: EHR Migration and Conversion
- description: Pharma and life sciences teams pull de-identified real-world data for clinical research and post-market surveillance.
  name: Life Sciences Real-World Data
- description: Hydrate Snowflake, Databricks, BigQuery, S3, and Azure data lakes with normalized clinical data for analytics and ML.
  name: Cloud Data Warehouse Hydration
website: https://www.redoxengine.com
---
