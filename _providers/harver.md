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
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Harver Agentic Access
  operation_count: 54
  slug: harver-agentic-access
  summary_line: 54 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The accounts API from Harver — 16 operation(s) for accounts.
  name: Harver Accounts API
  slug: harver-accounts-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The applications API from Harver — 12 operation(s) for applications.
  name: Harver Applications API
  slug: harver-applications-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The candidate-statuses API from Harver — 1 operation(s) for candidate-statuses.
  name: Harver Candidate Statuses API
  slug: harver-candidate-statuses-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The candidateApplications API from Harver — 1 operation(s) for candidateapplications.
  name: Harver Candidate Applications API
  slug: harver-candidateapplications-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The scheduling API from Harver — 2 operation(s) for scheduling.
  name: Harver Scheduling API
  slug: harver-scheduling-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The user-profile API from Harver — 3 operation(s) for user-profile.
  name: Harver User Profile API
  slug: harver-user-profile-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The vacancies API from Harver — 6 operation(s) for vacancies.
  name: Harver Vacancies API
  slug: harver-vacancies-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The webhook API from Harver — 1 operation(s) for webhook.
  name: Harver Webhook API
  slug: harver-webhook-api
- baseURL: https://api.harver.com/api/v1.0/
  baseurl_source: declared
  description: The oauth API from Harver — 3 operation(s) for oauth.
  name: Harver OAUTH API
  slug: harver-oauth-api
artifact_total: 27
asyncapis:
- description: ''
  name: Harver Webhooks
  slug: harver-webhooks
collections:
- collection_type: open
  name: Harver Public accounts API
  slug: open-harver-accounts-api
- collection_type: open
  name: Harver Public accounts applications API
  slug: open-harver-applications-api
- collection_type: open
  name: Harver Public accounts candidate-statuses API
  slug: open-harver-candidate-statuses-api
- collection_type: open
  name: Harver Public accounts candidateApplications API
  slug: open-harver-candidateapplications-api
- collection_type: open
  name: Harver Public accounts oauth API
  slug: open-harver-oauth-api
- collection_type: open
  name: Harver Public accounts scheduling API
  slug: open-harver-scheduling-api
- collection_type: open
  name: Harver Public accounts user-profile API
  slug: open-harver-user-profile-api
- collection_type: open
  name: Harver Public accounts vacancies API
  slug: open-harver-vacancies-api
- collection_type: open
  name: Harver Public accounts webhook API
  slug: open-harver-webhook-api
common:
- group: company
  title: ''
  type: Blog
  url: https://harver.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://harver.com/feed/
- group: other
  href: https://artifacts.apis.io/harver/capabilities/harver-capability-edges.yml
  title: Harver Business Capability Map
  type: CapabilityMap
  url: capabilities/harver-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://harver.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.harver.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.harver.com/docs
- group: company
  title: ''
  type: Blog
  url: https://harver.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://knowledge.harver.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harver.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harver-engineering
- group: auth
  href: https://artifacts.apis.io/harver/authentication/harver-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harver-authentication.yml
- group: design
  href: https://artifacts.apis.io/harver/conventions/harver-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harver-conventions.yml
- group: design
  href: https://artifacts.apis.io/harver/errors/harver-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harver-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harver/lifecycle/harver-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harver-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harver/conformance/harver-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harver-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://harver.com/security/
- group: design
  href: https://artifacts.apis.io/harver/data-model/harver-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harver-data-model.yml
- group: start
  href: https://artifacts.apis.io/harver/sandbox/harver-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/harver-sandbox.yml
- group: design
  href: https://artifacts.apis.io/harver/asyncapi/harver-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/harver-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/harver/mcp/harver-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/harver-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harver/llms/harver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harver-llms.txt
- group: other
  href: https://artifacts.apis.io/harver/overlays/harver-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/harver-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/harver/well-known/harver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harver-well-known.yml
- group: auth
  href: https://artifacts.apis.io/harver/well-known/harver-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/harver-security.txt
- group: agent
  href: https://artifacts.apis.io/harver/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/harver/agentic-access/harver-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harver-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://harver.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/harver/security/harver-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harver-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harver/security/harver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harver-domain-security.yml
- group: other
  href: https://artifacts.apis.io/harver/privacy/harver-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harver-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harver/compliance/harver-compliance.yml
  title: ''
  type: Attestations
  url: compliance/harver-compliance.yml
created: '2026-07-17'
description: Harver is a Talent Intelligence platform for pre-employment assessment, automated interview scheduling and reference checking that helps organizations make data-driven, less-biased hiring decisions at scale. Harver's Public API (OpenAPI 3.0, v1.37.0) is available to Harver customers and lets ATS and HR systems submit candidates, create applications and magic-links, retrieve matching scores, module results and report links, manage vacancies, locations, regions and job functions, and subscribe to candidate-lifecycle webhooks. Authentication is OAuth2 client_credentials; resources use a JSON:API-style envelope, responses are rate-limited (Ratelimit-Limit/Reset, 429) and carry an X-Correlation-Id. Harver was surfaced as an Insight Partners portfolio company.
image: https://harver.com/wp-content/uploads/2026/01/harver-lp-brand-V2-1.jpg
layout: provider
modified: '2026-10-06'
name: Harver
nav: Providers
network: true
overview: 'Harver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Applications API, Candidate Statuses API, and 6 more. Tagged areas include Company, Human Resources, Recruiting, Hiring, and Talent Intelligence.


  The Harver catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Harver''s developer surface includes engineering blog, documentation, API reference, support, authentication, sandbox, and 25 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Harver API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 9
  slug: harver-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 18.8
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.6
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 51.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/harver/harver-2026-07-25T220747.png
security:
- kind: authentication
  name: Harver Authentication
  slug: harver-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Harver Domain Security
  slug: harver-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Harver Vulnerability Disclosure
  slug: harver-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Poll a vacancy for newly completed candidates
  slug: harver-poll-new-candidates
  url: https://artifacts.apis.io/harver/skills/harver-poll-new-candidates.md
- name: Retrieve an application's results and reports
  slug: harver-retrieve-application-results
  url: https://artifacts.apis.io/harver/skills/harver-retrieve-application-results.md
- name: Submit a candidate and create an application
  slug: harver-submit-candidate-application
  url: https://artifacts.apis.io/harver/skills/harver-submit-candidate-application.md
slug: harver
tags:
- Company
- Human Resources
- Recruiting
- Hiring
- Talent Intelligence
- Pre-Employment Assessment
- Candidate Experience
- Applicant Tracking
website: https://harver.com/
---
