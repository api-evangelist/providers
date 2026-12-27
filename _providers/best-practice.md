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
  - '{''url'': ''https://bpsoftware.net/'', ''status'': 301, ''note'': ''declared website redirects to https://bestpracticesoftware.com/ — a different registrable domain (bpsoftware.net -> bestpracticesoftware.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Best Practice Software Agentic Access
  operation_count: 29
  slug: best-practice-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 2
apis:
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Query practice data using FHIR resources.
  name: Best Practice Software FHIR API
  phrasing_intents:
  - id: getFhirQuery
    intent: Search FHIR resources via GET
    question: How do I search a desktop site's FHIR resources with a long query string?
  - id: postFhirSearch
    intent: Search FHIR resources with a POST body
    question: Is there a POST endpoint for FHIR searches that keeps PII out of the URL?
  - id: getIntegratorSitesBySiteIdFhirR4ByFhirParameters
    intent: Search FHIR resources via GET (integrator)
    question: Can I search FHIR resources on an integrator site with a GET request?
  - id: postIntegratorSitesBySiteIdFhirR4ByResourceSearch
    intent: Search FHIR resources with a POST body (integrator)
    question: Is there a POST FHIR search for integrator sites?
  phrasing_ops: 4
  slug: best-practice-fhir-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: The Registered Queries API from Best Practice Software — 6 operation(s) for registered queries.
  name: Best Practice Software Registered Queries API
  phrasing_intents:
  - id: createRegisteredQuery
    intent: Create a registered query
    question: How do I schedule a command to run on a desktop site at a set frequency?
  - id: getRegisteredQueries
    intent: List a site's registered queries
    question: Which queries are queued and active on a desktop site?
  - id: getRegisteredQuery
    intent: Get a registered query
    question: What frequency and duration does a registered query run at?
  - id: cancelRegisteredQuery
    intent: Cancel a registered query
    question: How do I stop a registered query that's still queued?
  - id: getRegisteredQueryResult
    intent: Get a registered query's results
    question: Where do I fetch the output of a registered query that already ran?
  - id: postIntegratorSitesBySiteIdQueriesRegistered
    intent: Create a registered query (integrator)
    question: How do I schedule a command to run on a site from the integrator API?
  - id: getIntegratorSitesBySiteIdQueriesRegistered
    intent: List a site's registered queries (integrator)
    question: Which queries are queued and active on a site from the integrator perspective?
  - id: getIntegratorSitesBySiteIdQueriesRegisteredByQueryId
    intent: Get a registered query (integrator)
    question: What frequency and duration does a registered query run at from the integrator API?
  phrasing_ops: 10
  slug: best-practice-registered-queries-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Endpoints for practice onboarding and site metadata.
  name: Best Practice Software Sites API
  phrasing_intents:
  - id: Integrator_PairSite
    intent: Pair an integrator with a site
    question: How do I connect my integrator to a practice management site?
  - id: pairSite
    intent: Pair with a site (legacy)
    question: Is the older pairSite endpoint still supported?
  - id: getSites
    intent: Find sites by PMS ID
    question: How do I get Halo GUIDs for sites matching a PMS ID?
  - id: getSite
    intent: Check a site's status
    question: Is a site paired and ready for API access?
  phrasing_ops: 4
  slug: best-practice-sites-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Send SQL queries to practices as immediate, async or registered queries. **Immediate queries** are small, time-sensitive queries that return a result in seconds. Response size is limited to 8MB. **Asy
  name: Best Practice Software SQL Passthrough API
  phrasing_intents:
  - id: createImmediateQuery
    intent: Run a SQL query and return results right away
    question: How do I run a SQL query on a site and get the results back immediately?
  - id: createAsyncQuery
    intent: Queue a SQL query to run later
    question: Can I queue a long-running SQL query and check on it later?
  - id: getQuery
    intent: Check the status of a SQL query
    question: Has my queued SQL query finished yet?
  - id: getResultPage
    intent: Get one page of results from an async query
    question: How do I fetch the next page of results from a long SQL query?
  - id: postIntegratorSitesBySiteIdQueriesImmediate
    intent: Run a SQL query through the integrator API
    question: Can an integrator run a SQL query on a site and get results back right away?
  - id: postIntegratorSitesBySiteIdQueriesAsync
    intent: Queue a SQL query through the integrator API
    question: Can an integrator queue a SQL query for a site to run later?
  - id: getIntegratorSitesBySiteIdQueriesByQueryId
    intent: Check an integrator query's status
    question: Has the integrator-run SQL query finished?
  - id: getQueryStatusBatch
    intent: Check status of several queries at once
    question: Can I check the status of many queries in one integrator request?
  phrasing_ops: 10
  slug: best-practice-sql-passthrough-api
- baseURL: https://api.haloconnect.io
  baseurl_source: declared
  description: Obtain authorization tokens for desktop applications to authenticate API requests.
  name: Best Practice Software Tokens API
  phrasing_intents:
  - id: obtainToken
    intent: Get an authorization token for a desktop app
    question: How do I get an authorization token for a desktop application?
  phrasing_ops: 1
  slug: best-practice-tokens-api
artifact_total: 15
asyncapis:
- description: ''
  name: Best Practice Webhooks
  slug: best-practice-webhooks
collections:
- collection_type: open
  name: Halo Cloud API for Desktop Applications
  slug: open-haloconnect-desktop
- collection_type: open
  name: Halo Cloud API for Integrators
  slug: open-haloconnect-integrator
common:
- group: other
  href: https://artifacts.apis.io/best-practice/capabilities/best-practice-capability-edges.yml
  title: Best Practice Software Business Capability Map
  type: CapabilityMap
  url: capabilities/best-practice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/best-practice/agentic-access/best-practice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/best-practice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/best-practice/security/best-practice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/best-practice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/best-practice/authentication/best-practice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/best-practice-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bpsoftware.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.haloconnect.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.haloconnect.io/halo-cloud/overview/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.haloconnect.io/api-reference/integrator-openapi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.haloconnect.io/halo-cloud/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://haloconnect.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.haloconnect.io/
- group: operate
  title: ''
  type: Support
  url: https://bpsoftware.net/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bpsoftware.net/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bpsoftware.net/privacy-policy/
- group: design
  href: https://artifacts.apis.io/best-practice/conventions/best-practice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/best-practice-conventions.yml
- group: design
  href: https://artifacts.apis.io/best-practice/errors/best-practice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/best-practice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/best-practice/lifecycle/best-practice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/best-practice-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/best-practice/lifecycle/best-practice-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/best-practice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/best-practice/conformance/best-practice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/best-practice-conformance.yml
- group: design
  href: https://artifacts.apis.io/best-practice/data-model/best-practice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/best-practice-data-model.yml
- group: agent
  href: https://artifacts.apis.io/best-practice/well-known/best-practice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/best-practice-well-known.yml
- group: start
  href: https://artifacts.apis.io/best-practice/sandbox/best-practice-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/best-practice-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/best-practice/changelog/best-practice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/best-practice-changelog.yml
- group: design
  href: https://artifacts.apis.io/best-practice/asyncapi/best-practice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/best-practice-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/best-practice/mcp/best-practice-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/best-practice-mcp.yml
- group: agent
  href: https://artifacts.apis.io/best-practice/llms/best-practice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/best-practice-llms.txt
- group: other
  href: https://artifacts.apis.io/best-practice/overlays/best-practice-integrator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/best-practice-integrator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/best-practice/overlays/best-practice-desktop-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/best-practice-desktop-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/best-practice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/best-practice/terms/best-practice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/best-practice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/best-practice/privacy/best-practice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/best-practice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/best-practice/eligibility/best-practice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/best-practice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/best-practice/ai-preferences/best-practice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/best-practice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/best-practice/data-license/best-practice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/best-practice-data-license.yml
created: '2026-07-24'
description: Best Practice Software is an Australian clinical and practice-management software company, headquartered in Bundaberg, Queensland, and one half of the Australian GP-software duopoly (alongside MedicalDirector). Its flagship products - Bp Premier (general practice), Bp VIP.net (specialist and allied), and Bp Allied - run in thousands of Australian medical practices. Best Practice's programmatic surface is delivered through Halo Connect (Halo Cloud / Halo Link), a FHIR-based integration platform that lets approved partners query practice data over a modern API instead of the legacy SQL database. The FHIR API for Bp Premier is built to the AU Base 4.1.0 implementation guide, falling back to HL7 FHIR R4 (4.0.1), and exposes resources such as Patient, Appointment, Slot (Find Free Slots) and a Patient $summary document. Halo Cloud also offers SQL Passthrough and Registered Queries for structured practice data. Access is gated - integrators require a Halo Cloud subscription plus per-practice
  pairing and PMS-managed database credentials, authenticated with an Azure API Management subscription key (desktop apps additionally use a bearer JWT and device id). This is not a self-serve public API; it is a partner-onboarded, standards-aligned interoperability layer for the Australian primary-care market.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Best Practice Software
nav: Providers
network: true
overview: 'Best Practice Software publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including FHIR API, Registered Queries API, Sites API, and 2 more. Tagged areas include Healthcare, Australia, Electronic Health Records, FHIR, and HL7.


  The Best Practice Software catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Best Practice Software''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 27 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Best Practice Software API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 7
  slug: best-practice-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.24
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 62.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.2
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
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/best-practice/best-practice-2026-07-25T202754.png
security:
- kind: authentication
  name: Best Practice Software Authentication
  slug: best-practice-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Best Practice Software Domain Security
  slug: best-practice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run an async SQL Passthrough query and page results
  slug: best-practice-async-sql-query
  url: https://artifacts.apis.io/best-practice/skills/best-practice-async-sql-query.md
- name: FHIR patient lookup and summary (Bp Premier)
  slug: best-practice-fhir-patient-lookup
  url: https://artifacts.apis.io/best-practice/skills/best-practice-fhir-patient-lookup.md
- name: Register a recurring query and receive webhook notifications
  slug: best-practice-registered-query-webhook
  url: https://artifacts.apis.io/best-practice/skills/best-practice-registered-query-webhook.md
slug: best-practice
tags:
- Healthcare
- Australia
- Electronic Health Records
- FHIR
- HL7
- Interoperability
- AU Base
- Practice Management
- General Practice
- Appointments
- Scheduling
website: https://bpsoftware.net/
---
