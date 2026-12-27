---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Wellhub Agentic Access
  operation_count: 10
  slug: wellhub-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.clients.wellhub.com
  baseurl_source: declared
  description: Endpoints for listing companies associated with the authenticated entity.
  name: Wellhub Companies API
  phrasing_intents:
  - id: getV1Companies
    intent: List companies under my entity
    question: Which companies are under my entity?
  phrasing_ops: 1
  slug: wellhub-companies-api
- baseURL: https://api.clients.wellhub.com
  baseurl_source: declared
  description: Endpoints for listing employees associated with a company or entity.
  name: Wellhub Employees API
  phrasing_intents:
  - id: getV1CompaniesByCompanyTaxIdEmployees
    intent: List employees of a company by tax ID
    question: How do I list all employees of a company when I know its tax ID?
  - id: getV1Employees
    intent: List employees of a single entity
    question: How do I get every employee record for my single-entity client?
  phrasing_ops: 2
  slug: wellhub-employees-api
- baseURL: https://api.clients.wellhub.com
  baseurl_source: declared
  description: 'Endpoints for managing eligibility batch jobs. A job follows a lifecycle: Create → Add Items → Submit → Monitor. After submission, the job transitions through the following statuses: - `PENDING` — job'
  name: Wellhub Jobs API
  phrasing_intents:
  - id: postV1EligibilityJobs
    intent: Create an eligibility batch job
    question: How do I start a batch of eligibility records for newcomers and leavers?
  - id: getV1EligibilityJobsByJobIdItems
    intent: List items in an eligibility job
    question: Which employees have been added to my eligibility job?
  - id: postV1EligibilityJobsByJobIdItems
    intent: Add employees to an eligibility job
    question: How do I add employee records to an eligibility job?
  - id: postV1EligibilityJobsByJobIdSubmit
    intent: Submit an eligibility job for processing
    question: How do I submit a draft eligibility job for processing?
  - id: getV1EligibilityJobsByJobIdStatus
    intent: Check an eligibility job's status
    question: Has my eligibility job finished processing?
  - id: getV1EligibilityJobsByJobIdErrors
    intent: List errors in an eligibility job
    question: Which records failed processing in my eligibility job?
  phrasing_ops: 6
  slug: wellhub-jobs-api
- baseURL: https://api.clients.wellhub.com
  baseurl_source: declared
  description: Endpoints for obtaining access tokens using the OAuth 2.0 Client Credentials flow.
  name: Wellhub O Auth API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for the API
    question: How do I get a bearer token to call the protected endpoints?
  phrasing_ops: 1
  slug: wellhub-oauth-api
artifact_total: 15
collections:
- collection_type: open
  name: Integrations Companies API
  slug: open-wellhub-companies-api
- collection_type: open
  name: Integrations Companies Employees API
  slug: open-wellhub-employees-api
- collection_type: open
  name: Integrations Companies Jobs API
  slug: open-wellhub-jobs-api
- collection_type: open
  name: Integrations Companies OAuth API
  slug: open-wellhub-oauth-api
common:
- group: other
  href: https://artifacts.apis.io/wellhub/capabilities/wellhub-capability-edges.yml
  title: Wellhub Business Capability Map
  type: CapabilityMap
  url: capabilities/wellhub-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/wellhub/overlays/wellhub-integrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wellhub-integrations-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wellhub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-hub.wellhub.com/docs/integrations/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer-hub.wellhub.com/docs/integrations/api/eligibility/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-hub.wellhub.com/docs/integrations/api/getting-started/
- group: auth
  href: https://artifacts.apis.io/wellhub/authentication/wellhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellhub-authentication.yml
- group: design
  href: https://artifacts.apis.io/wellhub/conventions/wellhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wellhub-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wellhub/rate-limits/wellhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wellhub-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wellhub/errors/wellhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wellhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wellhub/lifecycle/wellhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wellhub-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/wellhub/sandbox/wellhub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wellhub-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wellhub/data-model/wellhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wellhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/wellhub/conformance/wellhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellhub-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.wellhub.com/
- group: agent
  href: https://artifacts.apis.io/wellhub/mcp/wellhub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wellhub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wellhub/skills/wellhub-sync-eligibility.md
  title: ''
  type: AgentSkill
  url: skills/wellhub-sync-eligibility.md
- group: agent
  href: https://artifacts.apis.io/wellhub/agentic-access/wellhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellhub-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/wellhub/llms/wellhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellhub-llms.txt
- group: auth
  href: https://artifacts.apis.io/wellhub/security/wellhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wellhub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wellhub/security/wellhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellhub-domain-security.yml
- group: start
  title: ''
  type: SignUp
  url: https://clients.wellhub.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellhub.com/en-us/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellhub.com/en-us/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.gympass.com/us/blog
- group: operate
  title: ''
  type: Support
  url: https://www.gympass.com/us/faq
- group: company
  title: ''
  type: Website
  url: https://wellhub.com
- group: commercial
  href: https://artifacts.apis.io/wellhub/terms/wellhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellhub/privacy/wellhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wellhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wellhub/eligibility/wellhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellhub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wellhub/data-license/wellhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellhub-data-license.yml
created: '2026-07-17'
description: 'Wellhub (formerly Gympass) is a corporate wellbeing platform that gives employees access to a network of fitness, mindfulness, therapy, nutrition, and sleep partners through their employer''s benefits program. For system integrators it publishes a public Integrations API: an OAuth2 client-credentials REST API that lets a client''s HR or payroll system sync employee eligibility to Wellhub in real time, so employees gain access on hire and lose it on termination. The API models eligibility as batch jobs (create a job, add up to 500 items, submit, then poll status and read per-record errors) and is documented on a Stoplight-powered developer hub with a downloadable OpenAPI 3.0 contract and a synthetic-data Sandbox. Wellhub is backed by Atomico, HV Capital, and SoftBank Vision Fund.'
image: https://wellhub.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Wellhub
nav: Providers
network: true
overview: 'Wellhub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Employees API, Jobs API, and 1 more. Tagged areas include Company, Health, Wellbeing, Corporate Benefits, and Fitness.


  The Wellhub catalog on APIs.io includes 1 Spectral governance ruleset.


  Wellhub''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, signup flow, engineering blog, and 24 more developer resources.'
random_paper: 35
rate_limits:
- limit_count: 10
  name: Wellhub Rate Limits
  slug: wellhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Wellhub API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: wellhub-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.57
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wellhub/wellhub-2026-08-17T082909.png
security:
- kind: authentication
  name: Wellhub Authentication
  slug: wellhub-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wellhub Domain Security
  slug: wellhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wellhub Trust Center
  slug: wellhub-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: Sync employee eligibility to Wellhub
  slug: wellhub-sync-eligibility
  url: https://artifacts.apis.io/wellhub/skills/wellhub-sync-eligibility.md
slug: wellhub
tags:
- Company
- Health
- Wellbeing
- Corporate Benefits
- Fitness
- Human Resources
- Eligibility
- Employee Benefits
website: https://wellhub.com
---
