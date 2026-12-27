---
access_model:
  confidence: high
  label: Enterprise · Requires approval
  onboarding: approval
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: 1upHealth's managed HL7 FHIR R4 (4.0.1) REST API cloud server, exposing 144 FHIR resource types with SMART-on-FHIR OAuth 2.0 security. Publishes a live CapabilityStatement at /fhir/r4/metadata.
  name: 1up FHIR API (R4)
  slug: 1uphealth-fhir-r4-api
- description: 1upHealth's managed HL7 FHIR STU3 (3.0.2) REST API cloud server, exposing 117 FHIR resource types. Publishes a live CapabilityStatement at /fhir/stu3/metadata.
  name: 1up FHIR API (STU3)
  slug: 1uphealth-fhir-stu3-api
- description: 1upHealth's managed HL7 FHIR DSTU2 (1.0.2) REST API cloud server, exposing 94 FHIR resource types. Publishes a live Conformance statement at /fhir/dstu2/metadata.
  name: 1up FHIR API (DSTU2)
  slug: 1uphealth-fhir-dstu2-api
- description: CMS Patient Access solution delivering member clinical and claims data to patient-authorized third-party apps over FHIR, aligned to the CARIN Blue Button and US Core implementation guides.
  name: 1up Patient Access API
  slug: 1uphealth-patient-access-api
- description: CMS Provider Access solution enabling payers to share member data with in-network providers over FHIR, aligned to the Da Vinci implementation guides.
  name: 1up Provider Access API
  slug: 1uphealth-provider-access-api
- description: CMS Payer-to-Payer Data Exchange solution for sharing a member's historical clinical and claims data between health plans over FHIR when a member changes payers.
  name: 1up Payer-to-Payer Data Exchange API
  slug: 1uphealth-payer-to-payer-api
- description: Publicly accessible FHIR Provider Directory publishing accurate provider and network listings, aligned to the Da Vinci PDEX Plan-Net implementation guide.
  name: 1up Provider Directory API
  slug: 1uphealth-provider-directory-api
- description: CMS-0057-F Electronic Prior Authorization solution automating prior authorization submission and decisioning over FHIR, aligned to the Da Vinci PAS / DTR / CRD implementation guides.
  name: 1up Electronic Prior Authorization API
  slug: 1uphealth-epa-api
- description: Connectivity solution that acquires patient-authorized clinical records from a national network of EHR/provider and payer connections and normalizes them into the 1up FHIR data store.
  name: 1up Patient Connect
  slug: 1uphealth-patient-connect-api
- description: Population-scale connectivity and Bulk Data (Flat FHIR) export solution for acquiring and computing over large member/patient populations as FHIR.
  name: 1up Population Connect (Bulk FHIR)
  slug: 1uphealth-population-connect-api
artifact_total: 24
asyncapis:
- description: ''
  name: 1Uphealth Subscription Webhooks
  slug: 1uphealth-subscription-webhooks
common:
- group: design
  href: https://artifacts.apis.io/1uphealth/json-ld/1uphealth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1uphealth-context.jsonld
- group: other
  href: https://artifacts.apis.io/1uphealth/a2a/1uphealth-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/1uphealth-a2a.yml
- group: agent
  href: https://artifacts.apis.io/1uphealth/mcp/1uphealth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1uphealth-mcp.yml
- group: other
  href: https://artifacts.apis.io/1uphealth/hosts/1uphealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1uphealth-hosts.yml
- group: build
  href: https://artifacts.apis.io/1uphealth/integrations/1uphealth-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/1uphealth-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/1uphealth/vendors/1uphealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/1uphealth-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://1up.health/news/
- group: other
  title: ''
  type: Leadership
  url: https://1up.health/leadership/
- group: auth
  href: https://artifacts.apis.io/1uphealth/security/1uphealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/1uphealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/1uphealth/security/1uphealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1uphealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1up.health/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.1up.health/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.1up.health/
- group: start
  title: ''
  type: DeveloperConsole
  url: https://developer.1up.health/
- group: company
  title: ''
  type: Blog
  url: https://1up.health/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.1up.health/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.1up.health/
- group: auth
  title: ''
  type: Security
  url: https://trust.1up.health/
- group: operate
  title: ''
  type: Support
  url: https://1uphealth.my.site.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.1up.health/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1uphealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1up.health/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1up.health/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.1up.health/help-center/Content/en-US/api-references/rest-api-reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.1up.health/docs/get-started/faq
- group: build
  title: ''
  type: Postman
  url: https://docs.1up.health/help-center/Content/en-US/get-started/quick-start/postman.html
- group: auth
  href: https://artifacts.apis.io/1uphealth/authentication/1uphealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1uphealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1uphealth/scopes/1uphealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1uphealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/conventions/1uphealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1uphealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/conventions/1uphealth-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1uphealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/conformance/1uphealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1uphealth-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.1up.health/
- group: design
  href: https://artifacts.apis.io/1uphealth/errors/1uphealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1uphealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/lifecycle/1uphealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1uphealth-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/1uphealth/changelog/1uphealth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/1uphealth-changelog.yml
- group: agent
  href: https://artifacts.apis.io/1uphealth/llms/1uphealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1uphealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/1uphealth/mcp/1uphealth-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/1uphealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/1uphealth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/1uphealth/sandbox/1uphealth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1uphealth-sandbox.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/asyncapi/1uphealth-subscription-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/1uphealth-subscription-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/1uphealth/well-known/1uphealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1uphealth-well-known.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/1uphealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1uphealth/
- group: other
  title: ''
  type: X
  url: https://x.com/1up_health
- group: company
  title: ''
  type: BlogRSS
  url: https://1up.health/blog/feed/
- group: design
  href: https://artifacts.apis.io/1uphealth/json-ld/1uphealth-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/1uphealth-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/1uphealth/plans/1uphealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1uphealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1uphealth/rate-limits/1uphealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1uphealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1uphealth/finops/1uphealth-finops.yml
  title: ''
  type: FinOps
  url: finops/1uphealth-finops.yml
- group: build
  href: https://artifacts.apis.io/1uphealth/packages/1uphealth-packages.yml
  title: ''
  type: Packages
  url: packages/1uphealth-packages.yml
- group: build
  href: https://artifacts.apis.io/1uphealth/packages/1uphealth-packages.yml
  title: ''
  type: SDKs
  url: packages/1uphealth-packages.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/components/1uphealth-components.yml
  title: ''
  type: Components
  url: components/1uphealth-components.yml
- group: design
  href: https://artifacts.apis.io/1uphealth/data-model/1uphealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1uphealth-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/1uphealth/terms/1uphealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/1uphealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/1uphealth/privacy/1uphealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/1uphealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/1uphealth/eligibility/1uphealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/1uphealth-eligibility.yml
created: '2026-07-24'
description: 1upHealth is a US healthcare data interoperability company, founded in 2017 and headquartered in Boston, Massachusetts, that operates an HL7 FHIR-first health data platform for claims and clinical data acquisition, exchange, and compute. Built on a lakehouse architecture, the platform lets health plans, providers, and digital health developers ingest, normalize, store, and query patient and member data as FHIR, and ships modular solutions aligned to US federal interoperability mandates - Patient Access, Provider Access, Payer-to-Payer Data Exchange, Provider Directory, Formulary, and Electronic Prior Authorization (CMS Interoperability & Prior Authorization, CMS-0057-F). 1upHealth runs a managed, HIPAA-compliant FHIR REST API cloud server exposing FHIR R4 (4.0.1), STU3 (3.0.2), and DSTU2 (1.0.2) endpoints, each publishing a live CapabilityStatement, secured with SMART-on-FHIR OAuth 2.0. The company is HITRUST, SOC 2, and HIPAA aligned. Home market is the United States. Developer
  documentation is public at docs.1up.health, while provisioning API credentials and the developer console require an account (gated self-serve / partner onboarding).
finops:
- has_sources: true
  method: derived
  name: 1upHealth Finops
  primary_unit: ''
  service_category: ''
  slug: 1uphealth-finops
  template: true
graphqls:
- description: '1upHealth provides a GraphQL API endpoint layered on top of its FHIR R4 platform, enabling clients to query FHIR resources and 1upHealth-specific data objects using a single, flexible query language. '
  name: 1upHealth GraphQL API
  slug: 1uphealth-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
jsonld:
- class_count: 32
  name: 1Uphealth Context
  property_count: 0
  slug: 1uphealth-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.1up.health over HTTP; 2 tools listed.
  name: 1upHealth MCP Server
  slug: 1uphealth-fhir
modified: '2026-08-14'
name: 1upHealth
nav: Providers
network: true
overview: '1upHealth is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, FHIR, HL7, and Interoperability.


  The 1upHealth catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 JSON-LD context.


  1upHealth''s developer surface includes documentation, engineering blog, support, signup flow, API reference, getting-started guide, authentication, and 49 more developer resources.'
plans:
- name: 1upHealth Plans Pricing
  plan_count: 6
  slug: 1uphealth-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: 1upHealth Rate Limits
  slug: 1uphealth-rate-limits
scopes:
- name: 1upHealth Scopes
  scope_count: 1
  slug: 1uphealth-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 12.1
      score: 42.1
      weight: 0.15
    base: 64.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.03
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.0
    catalog_earned_first_party: 24.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 64.5
    discoverability: 83.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 69.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/1uphealth/1uphealth-2026-07-25T181115.png
security:
- kind: authentication
  name: 1upHealth Authentication
  slug: 1uphealth-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: 1upHealth Domain Security
  slug: 1uphealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: 1upHealth Trust Center
  slug: 1uphealth-trust-center
  summary_line: SOC 2, HIPAA, CSA STAR
skill_count: 3
skills:
- name: bulk-export
  slug: 1uphealth-bulk-export
  url: https://artifacts.apis.io/1uphealth/skills/1uphealth-bulk-export.md
- name: query-patient-data
  slug: 1uphealth-query-patient-data
  url: https://artifacts.apis.io/1uphealth/skills/1uphealth-query-patient-data.md
- name: write-with-concurrency
  slug: 1uphealth-write-with-concurrency
  url: https://artifacts.apis.io/1uphealth/skills/1uphealth-write-with-concurrency.md
slug: 1uphealth
tags:
- Healthcare
- United States
- FHIR
- HL7
- Interoperability
- SMART on FHIR
- Payers
- Claims
- Patient Access
- Health Data
website: https://1up.health/
---
