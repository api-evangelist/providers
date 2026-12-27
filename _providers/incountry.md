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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for storing, searching, updating, and deleting regulated records inside a selected country's borders, authenticated with OAuth2 client-credentials and encrypted with AES-GCM. Supports sing
  name: InCountry REST API
  slug: incountry-rest-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/incountry/plans/incountry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incountry-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://incountry.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.incountry.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.incountry.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.incountry.com/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.incountry.com/data-residency-as-a-service/tutorial/
- group: company
  title: ''
  type: Blog
  url: https://incountry.com/news-blog/
- group: operate
  title: ''
  type: Support
  url: https://incountry.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://incountry.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://portal.incountry.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incountry.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incountry.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.incountry.com/
- group: build
  title: ''
  type: Postman
  url: https://docs.incountry.com/assets/files/RestAPI_Demo_oAuth.postman_collection-e8b012cac5488563ba466e6ea44c309c.json
- group: agent
  href: https://artifacts.apis.io/incountry/mcp/incountry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/incountry-mcp.yml
- group: auth
  href: https://artifacts.apis.io/incountry/authentication/incountry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incountry-authentication.yml
- group: build
  href: https://artifacts.apis.io/incountry/packages/incountry-packages.yml
  title: ''
  type: Packages
  url: packages/incountry-packages.yml
- group: build
  href: https://artifacts.apis.io/incountry/packages/incountry-packages.yml
  title: ''
  type: SDKs
  url: packages/incountry-packages.yml
- group: operate
  href: https://artifacts.apis.io/incountry/changelog/incountry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/incountry-changelog.yml
- group: design
  href: https://artifacts.apis.io/incountry/lifecycle/incountry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/incountry-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/incountry/conventions/incountry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/incountry-conventions.yml
- group: design
  href: https://artifacts.apis.io/incountry/errors/incountry-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/incountry-error-codes.yml
- group: design
  href: https://artifacts.apis.io/incountry/conformance/incountry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incountry-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://incountry.com/resource/security-and-compliance/
- group: auth
  href: https://artifacts.apis.io/incountry/security/incountry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/incountry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/incountry/security/incountry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incountry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/incountry/llms/incountry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incountry-llms.txt
- group: commercial
  href: https://artifacts.apis.io/incountry/terms/incountry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/incountry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/incountry/privacy/incountry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incountry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/incountry/compliance/incountry-compliance.yml
  title: ''
  type: Attestations
  url: compliance/incountry-compliance.yml
- group: other
  href: https://artifacts.apis.io/incountry/eligibility/incountry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/incountry-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/incountry/data-license/incountry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/incountry-data-license.yml
created: '2026-07-17'
description: InCountry is a data-residency-as-a-service (DRaaS) platform that lets companies store, process, and comply with the data-localization and privacy laws of specific countries without building in-country infrastructure. Its OAuth2-secured REST API stores regulated records (PII, financial, and health data) inside a chosen country's borders using AES-GCM 256-bit encryption, exposing CRUD, batch, search, aggregate, clone, and attachment operations keyed by country and record key. InCountry also operates AgentCloak, a hosted Model Context Protocol (MCP) server that anonymizes (cloaks) and restores (uncloaks) personally identifiable information for AI agents. The platform supports data residency across 90+ jurisdictions and is certified against SOC 2 Type II, ISO 27001, ISO 27701, PCI DSS, and HIPAA.
finops:
- has_sources: true
  method: derived
  name: InCountry Finops
  primary_unit: ''
  service_category: ''
  slug: incountry-finops
  template: true
image: https://incountry.com/wp-content/uploads/2019/07/logo.png
layout: provider
mcp_servers:
- description: 'AgentCloak is InCountry''s hosted Model Context Protocol (MCP) server that anonymizes (cloaks) personally identifiable information in text before it is sent to an LLM/agent and restores (uncloaks) the '
  name: InCountry MCP Server
  slug: incountry-agentcloak
modified: '2026-07-19'
name: InCountry
nav: Providers
network: true
overview: 'InCountry is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Company, Data Residency, Data Localization, Compliance, and Privacy.


  InCountry''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 25 more developer resources.'
plans:
- name: InCountry Plans Pricing
  plan_count: 2
  slug: incountry-plans-pricing
random_paper: 3
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 41.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.34
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 43.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incountry/incountry-2026-07-25T222340.png
security:
- kind: authentication
  name: InCountry Authentication
  slug: incountry-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: InCountry Domain Security
  slug: incountry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: InCountry Trust Center
  slug: incountry-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, SOC 3, ISO/IEC 27001:2022, ISO 27017, ISO 27018, ISO 27701, PCI DSS, HIPAA, CSA STAR Level 2, GxP
slug: incountry
tags:
- Company
- Data Residency
- Data Localization
- Compliance
- Privacy
- Data Security
- Encryption
- PII
- GDPR
- Data Sovereignty
- MCP
website: https://incountry.com/
---
