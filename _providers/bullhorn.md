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
    cli: quarter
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API over the Bullhorn Staffing Object Model — CRUD, query, Lucene search, mass update, resume parsing, and file attachments across Candidate, JobOrder, Placement, ClientCorporation, ClientContact
  name: Bullhorn REST API
  slug: bullhorn-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.bullhorn.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bullhorn.com
- group: docs
  title: ''
  type: Documentation
  url: https://bullhorn.github.io/rest-api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://bullhorn.github.io/rest-api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://bullhorn.github.io/rest-api-docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bullhorn
- group: operate
  title: ''
  type: Support
  url: https://www.bullhorn.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.bullhorn.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bullhorn.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bullhorn.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.bullhorn.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bullhorn.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bullhorn.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/bullhorn/authentication/bullhorn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bullhorn-authentication.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/conventions/bullhorn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bullhorn-conventions.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/errors/bullhorn-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bullhorn-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/lifecycle/bullhorn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bullhorn-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/bullhorn/packages/bullhorn-packages.yml
  title: ''
  type: Packages
  url: packages/bullhorn-packages.yml
- group: build
  href: https://artifacts.apis.io/bullhorn/packages/bullhorn-packages.yml
  title: ''
  type: SDKs
  url: packages/bullhorn-packages.yml
- group: build
  href: https://artifacts.apis.io/bullhorn/cli/bullhorn-cli.yml
  title: ''
  type: CLI
  url: cli/bullhorn-cli.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/components/bullhorn-components.yml
  title: ''
  type: Components
  url: components/bullhorn-components.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/data-model/bullhorn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bullhorn-data-model.yml
- group: design
  href: https://artifacts.apis.io/bullhorn/conformance/bullhorn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bullhorn-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bullhorn.com/security/
- group: auth
  href: https://artifacts.apis.io/bullhorn/security/bullhorn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bullhorn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bullhorn/security/bullhorn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bullhorn-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bullhorn/llms/bullhorn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bullhorn-llms.txt
- group: other
  href: https://artifacts.apis.io/bullhorn/privacy/bullhorn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bullhorn-privacy-policy.yml
created: '2026-07-17'
description: Bullhorn is a cloud-based CRM and applicant tracking system (ATS) built for the staffing and recruitment industry. Its REST API exposes the Bullhorn Staffing Object Model — Candidate, JobOrder, JobSubmission, Placement, ClientCorporation, ClientContact, Lead, Opportunity, Note, Appointment and related entities — with full CRUD, DB-backed query, Lucene full-text search, mass update, resume parsing, and file-attachment operations. Authentication is OAuth 2.0 (authorization_code + refresh_token) exchanged via a /login call for a short-lived BhRestToken session; API traffic routes to data-center-specific hosts discovered through the loginInfo endpoint. Bullhorn also publishes an official Java SDK, a Passport.js OAuth strategy, the Novo Elements Angular UI component library, and a CSV Data Loader CLI.
image: https://www.bullhorn.com/wp-content/themes/bullhorn/assets/images/bullhorn-logo.svg
layout: provider
modified: '2026-07-18'
name: Bullhorn
nav: Providers
network: true
overview: 'Bullhorn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Recruiting, Applicant Tracking, and CRM.


  Bullhorn''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 18.8
      score: 30.7
      weight: 0.15
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 37.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bullhorn/bullhorn-2026-07-25T204058.png
security:
- kind: authentication
  name: Bullhorn Authentication
  slug: bullhorn-authentication
  summary_line: oauth2/session-token · 2 schemes
- kind: domain-security
  name: Bullhorn Domain Security
  slug: bullhorn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bullhorn Trust Center
  slug: bullhorn-trust-center
  summary_line: SOC 2, GDPR
slug: bullhorn
tags:
- Company
- Staffing
- Recruiting
- Applicant Tracking
- CRM
- Human Resources
- REST
- OAuth
- Authentication
website: https://www.bullhorn.com/
---
