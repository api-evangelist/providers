---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Halo Connect Agentic Access
  operation_count: 29
  slug: halo-connect-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 2
apis:
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Endpoints for practice onboarding and site metadata.
  name: Halo Connect Sites API
  phrasing_intents:
  - id: Integrator_PairSite
    intent: Pair an integrator with a site
    question: How do I pair my integrator account with a practice management site?
  - id: pairSite
    intent: Pair with a site (legacy)
    question: Is the older pairSite endpoint still supported for pairing?
  - id: getSites
    intent: Find a site by its PMS ID
    question: How do I get the Halo GUID for a practice management site I already know?
  - id: getSite
    intent: Check a site's pairing status
    question: Has my integrator pairing with a site been accepted yet?
  phrasing_ops: 4
  slug: halo-connect-sites-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Obtain authorization tokens for desktop applications to authenticate API requests.
  name: Halo Connect Tokens API
  phrasing_intents:
  - id: obtainToken
    intent: Get an authorization token for a desktop app
    question: How do I get an auth token for a desktop application that uses SQL Passthrough or FHIR?
  phrasing_ops: 1
  slug: halo-connect-tokens-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Query practice data using FHIR resources.
  name: Halo Connect FHIR API
  phrasing_intents:
  - id: getFhirQuery
    intent: Search FHIR resources with a GET query
    question: How do I search a desktop site's FHIR resources with a long query string?
  - id: postFhirSearch
    intent: Search FHIR resources with a POST body
    question: Is there a POST endpoint for FHIR searches that keeps sensitive parameters out of logs?
  - id: getFhirQuery
    intent: Search FHIR resources with a GET query
    question: How do I search FHIR resources on a site through the integrator API?
  - id: postFhirSearch
    intent: Search FHIR resources with a POST body
    question: Is there a POST FHIR search for integrator sites that avoids URL length limits?
  phrasing_ops: 4
  slug: halo-connect-fhir-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: The Registered Queries API from Halo Connect, for registered queries.
  name: Halo Connect Registered Queries API
  phrasing_intents:
  - id: createRegisteredQuery
    intent: Create a registered query on a desktop site
    question: How do I schedule a command to run on a desktop site at a set frequency?
  - id: getRegisteredQueries
    intent: List registered queries on a desktop site
    question: Which queries are queued for execution on my desktop site?
  - id: getRegisteredQuery
    intent: Get a registered query on a desktop site
    question: What are the details of a registered query on a desktop site?
  - id: cancelRegisteredQuery
    intent: Cancel a registered query on a desktop site
    question: How do I stop a registered query on a desktop site before it runs?
  - id: getRegisteredQueryResult
    intent: Get results of a completed registered query
    question: Did my registered query on a desktop site finish, and what did it return?
  - id: createRegisteredQuery
    intent: Create a registered query for a site
    question: Can I register a custom query for a site to run at a set frequency?
  - id: getRegisteredQueries
    intent: List registered queries on an integrator site
    question: Which queries are queued for execution on my integrator site?
  - id: getRegisteredQuery
    intent: Get a registered query on an integrator site
    question: What are the details of a registered query on an integrator site?
  phrasing_ops: 10
  slug: halo-connect-registered-queries-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Send SQL queries to practices as immediate, async or registered queries. **Immediate queries** are small, time-sensitive queries that return a result in seconds. Response size is limited to 8MB. **Asy
  name: Halo Connect SQL Passthrough API
  phrasing_intents:
  - id: createImmediateQuery
    intent: Run a SQL query and return results right away
    question: How do I run a SQL query on a site and get the results in the same response?
  - id: createAsyncQuery
    intent: Queue a SQL query to run later
    question: Can I queue a long-running SQL query instead of waiting for it to finish?
  - id: getQuery
    intent: Check the status of a SQL query
    question: Has my queued SQL query finished yet?
  - id: getResultPage
    intent: Get one page of results from an async query
    question: How do I fetch the next page of results from a long SQL query?
  - id: createImmediateQuery
    intent: Run a SQL query immediately on a site
    question: How do I run a SQL query against a property management system site right away and get the results back?
  - id: createAsyncQuery
    intent: Queue a SQL query for a site
    question: Can I queue a long-running SQL query against a PMS site and check its status later?
  - id: getQuery
    intent: Check the status of a SQL query
    question: Did the async SQL query I submitted to a site finish or fail?
  - id: getQueryStatusBatch
    intent: Check the status of several queries at once
    question: Can I check the status of many SQL queries on a site in one request?
  phrasing_ops: 10
  slug: halo-connect-sql-passthrough-api
artifact_total: 18
asyncapis:
- description: Halo Cloud delivers HTTPS POST webhook notifications when an async or a registered query completes. The payload does NOT include the query result; the integrator retrieves results via the REST API usi
  name: Halo Connect Webhooks
  slug: halo-connect-webhooks-asyncapi
collections:
- collection_type: open
  name: Halo Cloud API for Desktop Applications
  slug: open-halo-connect-desktop
- collection_type: open
  name: Halo Cloud API for Integrators
  slug: open-halo-connect-integrator
common:
- group: design
  href: https://artifacts.apis.io/halo-connect/rules/halo-connect-rules.yml
  title: ''
  type: Spectral
  url: rules/halo-connect-rules.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/vocabulary/halo-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/halo-connect-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/halo-connect/security/halo-connect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/halo-connect-trust-center.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/errors/halo-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halo-connect-problem-types.yml
- group: other
  href: https://artifacts.apis.io/halo-connect/hosts/halo-connect-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/halo-connect-hosts.yml
- group: other
  href: https://artifacts.apis.io/halo-connect/vendors/halo-connect-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/halo-connect-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://haloconnect.io/signup?hsLang=en
- group: other
  href: https://artifacts.apis.io/halo-connect/capabilities/halo-connect-capability-edges.yml
  title: Halo Connect Business Capability Map
  type: X-CapabilityMap
  url: capabilities/halo-connect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/halo-connect/agentic-access/halo-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/halo-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/halo-connect/security/halo-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halo-connect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/halo-connect/authentication/halo-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halo-connect-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://haloconnect.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.haloconnect.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.haloconnect.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.haloconnect.io/api-reference/integrator-openapi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.haloconnect.io/halo-cloud/getting-started/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.haloconnect.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://haloconnect.io/trust
- group: company
  title: ''
  type: Blog
  url: https://haloconnect.io/blog
- group: operate
  href: https://artifacts.apis.io/halo-connect/changelog/halo-connect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/halo-connect-changelog.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/lifecycle/halo-connect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halo-connect-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://haloconnect.io/sla
- group: design
  href: https://artifacts.apis.io/halo-connect/errors/halo-connect-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/halo-connect-error-codes.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/conventions/halo-connect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halo-connect-conventions.yml
- group: start
  href: https://artifacts.apis.io/halo-connect/sandbox/halo-connect-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/halo-connect-sandbox.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/conformance/halo-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halo-connect-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://haloconnect.io/trust
- group: docs
  href: https://artifacts.apis.io/halo-connect/asyncapi/halo-connect-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/halo-connect-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/asyncapi/halo-connect-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/halo-connect-webhooks-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/halo-connect/security/halo-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halo-connect-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.haloconnect.io/security/
- group: agent
  href: https://artifacts.apis.io/halo-connect/mcp/halo-connect-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/halo-connect-mcp.yml
- group: design
  href: https://artifacts.apis.io/halo-connect/data-model/halo-connect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/halo-connect-data-model.yml
- group: agent
  href: https://artifacts.apis.io/halo-connect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/halo-connect/overlays/halo-connect-integrator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halo-connect-integrator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/halo-connect/overlays/halo-connect-desktop-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halo-connect-desktop-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/halo-connect/well-known/halo-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halo-connect-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haloconnect.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haloconnect.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://haloconnect.io/contact-us
- group: commercial
  href: https://artifacts.apis.io/halo-connect/terms/halo-connect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halo-connect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halo-connect/privacy/halo-connect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halo-connect-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/halo-connect/deprecation/halo-connect-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/halo-connect-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/halo-connect/eligibility/halo-connect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halo-connect-eligibility.yml
created: '2026-07-24'
description: Halo Connect is an Australian healthcare interoperability platform, founded in 2021 and headquartered in Brisbane, Queensland, that makes primary-care data integration simple by exposing on-premise practice management system (PMS) databases through a modern cloud API. Its Halo Link agent and Halo Cloud service let approved software integrators query systems such as Best Practice, Zedmed, and Dental4Windows using either SQL passthrough or a standards-based FHIR R4 (4.0.1) API built toward the AU Base 4.1.0 implementation guide, without maintaining a separate database agent per integration. Halo Connect built the first FHIR API for the Best Practice Premier medical-practice industry. The platform runs on Microsoft Azure hosted in Australia, and access is gated behind a Halo Cloud subscription using Azure API Management subscription keys and, for desktop applications, bearer JWT tokens issued from a token endpoint; there is no self-serve public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Halo Connect
nav: Providers
network: true
overview: 'Halo Connect publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Sites API, Tokens API, FHIR API, and 2 more. Tagged areas include Healthcare, Australia, FHIR, HL7, and Interoperability.


  The Halo Connect catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Halo Connect''s developer surface includes signup flow, authentication, documentation, API reference, getting-started guide, engineering blog, changelog, and 37 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Halo Connect API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 7
  slug: halo-connect-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 12.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 61.6
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/halo-connect/halo-connect-2026-07-25T220547.png
security:
- kind: authentication
  name: Halo Connect Authentication
  slug: halo-connect-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Halo Connect Domain Security
  slug: halo-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Halo Connect Vulnerability Disclosure
  slug: halo-connect-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Halo Connect Trust Center
  slug: halo-connect-trust-center
  summary_line: CyberCert SMB1001-2023 Level 3 (Gold), ISO 27001 (policies/procedures align to principles; not stated as certified)
skill_count: 4
skills:
- name: submit-an-async-query-and-collect-results
  slug: halo-connect-async-query-and-poll
  url: https://artifacts.apis.io/halo-connect/skills/halo-connect-async-query-and-poll.md
- name: search-primary-care-data-with-the-fhir-r4-api
  slug: halo-connect-fhir-search
  url: https://artifacts.apis.io/halo-connect/skills/halo-connect-fhir-search.md
- name: pair-a-site-and-run-an-immediate-query
  slug: halo-connect-pair-site-and-query
  url: https://artifacts.apis.io/halo-connect/skills/halo-connect-pair-site-and-query.md
- name: manage-registered-recurring-queries
  slug: halo-connect-registered-query
  url: https://artifacts.apis.io/halo-connect/skills/halo-connect-registered-query.md
slug: halo-connect
tags:
- Healthcare
- Australia
- FHIR
- HL7
- Interoperability
- Electronic Health Records
- Practice Management
- Primary Care
- AU Base
- Health Data
website: https://haloconnect.io/
---
