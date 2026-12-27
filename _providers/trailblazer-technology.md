---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Trailblazer Technology Agentic Access
  operation_count: 116
  slug: trailblazer-technology-agentic-access
  summary_line: 116 operations · 43 acting
api_count: 2
apis:
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Agency records and their agents
  name: Trailblazer Technology Agencies API
  slug: trailblazer-technology-agencies-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Agent records — create, contact updates, and reads.
  name: Trailblazer Technology Agents API
  slug: trailblazer-technology-agents-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Agency branches and their agent assignments — create, patch, assign, and read. Branch numbers auto-assign when blank and are unique per agency; agent-bound principals see no branches.
  name: Trailblazer Technology Branches API
  slug: trailblazer-technology-branches-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Query claim transactions — payments, reserves, recoveries, status history (partner-safe projection).
  name: Trailblazer Technology Claim Transactions API
  slug: trailblazer-technology-claim-transactions-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read claims (partner-safe projection).
  name: Trailblazer Technology Claims API
  slug: trailblazer-technology-claims-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: CRUD and query for tenant custom record types by alias — field shapes are per-tenant; see the metadata field catalog for each alias.
  name: Trailblazer Technology Custom Records API
  slug: trailblazer-technology-custom-records-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read documents and their presigned download URLs (partner-safe projection).
  name: Trailblazer Technology Documents API
  slug: trailblazer-technology-documents-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Service health and identity echo.
  name: Trailblazer Technology Health API
  slug: trailblazer-technology-health-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read invoices and their line items (partner-safe projection).
  name: Trailblazer Technology Invoices API
  slug: trailblazer-technology-invoices-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Track the status and settled result of asynchronous jobs.
  name: Trailblazer Technology Jobs API
  slug: trailblazer-technology-jobs-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Request loss-run reports and read loss-run configurations (partner-safe projection).
  name: Trailblazer Technology Loss Runs API
  slug: trailblazer-technology-loss-runs-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: 'Introspect the data model: record-type field catalogs and code-set values.'
  name: Trailblazer Technology Metadata API
  slug: trailblazer-technology-metadata-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read and log payments and their invoice allocations (partner-safe projection).
  name: Trailblazer Technology Payments API
  slug: trailblazer-technology-payments-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Stub, draft, edit, submit, delete, and read payroll reports (partner-safe projection).
  name: Trailblazer Technology Payroll Reports API
  slug: trailblazer-technology-payroll-reports-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read policies (partner-safe projection).
  name: Trailblazer Technology Policies API
  slug: trailblazer-technology-policies-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read policyholder ledger entries and credits (partner-safe projection).
  name: Trailblazer Technology Policyholder Ledger API
  slug: trailblazer-technology-policyholder-ledger-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Create, patch, and read policyholders (partner-safe projection).
  name: Trailblazer Technology Policyholders API
  slug: trailblazer-technology-policyholders-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Register and manage the partner's sub-principals (agencies, agents, policyholders) for persona-scoped access.
  name: Trailblazer Technology Principals API
  slug: trailblazer-technology-principals-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read products for productId discovery, with optional effective-date coverages (partner-safe projection).
  name: Trailblazer Technology Products API
  slug: trailblazer-technology-products-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read quotes (partner-safe projection).
  name: Trailblazer Technology Quotes API
  slug: trailblazer-technology-quotes-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Read the roles you can assign to principals, and the permissions each one grants.
  name: Trailblazer Technology Roles API
  slug: trailblazer-technology-roles-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Async-pipeline integration test endpoint.
  name: Trailblazer Technology Sandbox API
  slug: trailblazer-technology-sandbox-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: The OpenAPI specification (public).
  name: Trailblazer Technology Spec API
  slug: trailblazer-technology-spec-api
- baseURL: https://api.trailblazertech.com
  baseurl_source: declared
  description: Submit new-business intakes and manage their file attachments.
  name: Trailblazer Technology Submissions API
  slug: trailblazer-technology-submissions-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/trailblazer-technology/agentic-access/trailblazer-technology-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trailblazer-technology-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trailblazer-technology/rate-limits/trailblazer-technology-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trailblazer-technology-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/rules/trailblazer-technology-rules.yml
  title: ''
  type: Spectral
  url: rules/trailblazer-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/json-ld/trailblazer-technology-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trailblazer-technology-context.jsonld
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/vocabulary/trailblazer-technology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trailblazer-technology-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trailblazer-technology/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/data-model/trailblazer-technology-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trailblazer-technology-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trailblazer-technology/changelog/trailblazer-technology-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trailblazer-technology-changelog.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/conventions/trailblazer-technology-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trailblazer-technology-conventions.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/conventions/trailblazer-technology-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trailblazer-technology-conventions.yml
- group: start
  href: https://artifacts.apis.io/trailblazer-technology/sandbox/trailblazer-technology-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trailblazer-technology-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trailblazer-technology/authentication/trailblazer-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trailblazer-technology-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.trailblazertech.com/guides/versioning.html
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/lifecycle/trailblazer-technology-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trailblazer-technology-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/errors/trailblazer-technology-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trailblazer-technology-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trailblazer-technology/conformance/trailblazer-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trailblazer-technology-conformance.yml
- group: other
  href: https://artifacts.apis.io/trailblazer-technology/overlays/trailblazer-technology-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trailblazer-technology-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/trailblazer-technology/hosts/trailblazer-technology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trailblazer-technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/trailblazer-technology/vendors/trailblazer-technology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trailblazer-technology-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trailblazer-technology/scopes/trailblazer-technology-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trailblazer-technology-scopes.yml
- group: auth
  href: https://artifacts.apis.io/trailblazer-technology/security/trailblazer-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trailblazer-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trailblazertech.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.trailblazertech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.trailblazertech.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.trailblazertech.com/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.trailblazertech.com/guides/getting-started.html
- group: auth
  title: ''
  type: Authentication
  url: https://developers.trailblazertech.com/guides/authentication.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.trailblazertech.com/guides/changelog.html
- group: company
  title: ''
  type: Blog
  url: https://trailblazertech.com/blog
- group: other
  title: ''
  type: Leadership
  url: https://trailblazertech.com/our-team
- group: operate
  title: ''
  type: Contact
  url: https://trailblazertech.com/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trailblazertech.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trailblazertech.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trailblazer-technology/
created: '2026-12-23'
description: Trailblazer Technology, Inc. provides modern and affordable insurance policy administration and claims software purpose built for smaller insurers, including carriers, mutuals, self-insured groups and MGAs. Its suite covers Trailblazer-Portal, Rating, Billing, Policy Admin, Claims and Analytics. The Trailblazer External Partner API is a partner-facing REST API for reading policies, claims and submissions and for submitting new-business intakes (including ACORD 130 crosswalks and file uploads), secured with OAuth2 client_credentials, with every mutation running as an asynchronous job.
image: https://trailblazertech.com/hubfs/Logo.png
json_schemas:
- name: CursorPage
  property_count: 2
  slug: trailblazer-technology-cursor-page
jsonld:
- class_count: 1
  name: Trailblazer Technology Context
  property_count: 2
  slug: trailblazer-technology-context
layout: provider
modified: '2026-12-25'
name: Trailblazer Technology
nav: Providers
network: true
overview: 'Trailblazer Technology publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agencies API, Agents API, Branches API, and 21 more. Tagged areas include Company, Insurance, Insurtech, Policy Administration, and Claims Management.


  The Trailblazer Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trailblazer Technology''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 27 more developer resources.'
plans:
- name: Trailblazer Technology Plans Pricing
  plan_count: 0
  slug: trailblazer-technology-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Trailblazer Technology Rate Limits
  slug: trailblazer-technology-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Trailblazer Technology API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: trailblazer-technology-rules
scopes:
- name: Trailblazer Technology Scopes
  scope_count: 42
  slug: trailblazer-technology-scopes
  summary_line: 42 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 65.8
    developer_ergonomics: 59.9
    discoverability: 67.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trailblazer Technology Authentication
  slug: trailblazer-technology-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Trailblazer Technology Domain Security
  slug: trailblazer-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: trailblazer-technology-create-and-fetch-agent
  slug: trailblazer-technology-create-and-fetch-agent
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-create-and-fetch-agent.md
- name: trailblazer-technology-invoice-retrieval
  slug: trailblazer-technology-invoice-retrieval
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-invoice-retrieval.md
- name: trailblazer-technology-log-and-fetch-payment
  slug: trailblazer-technology-log-and-fetch-payment
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-log-and-fetch-payment.md
- name: record-and-reverse-payment
  slug: trailblazer-technology-record-and-reverse-payment
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-record-and-reverse-payment.md
- name: review-claim-financials
  slug: trailblazer-technology-review-claim-financials
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-review-claim-financials.md
- name: submit-new-business-submission
  slug: trailblazer-technology-submit-new-business-submission
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-submit-new-business-submission.md
- name: trailblazer-technology-submit-with-attachment
  slug: trailblazer-technology-submit-with-attachment
  url: https://artifacts.apis.io/trailblazer-technology/skills/trailblazer-technology-submit-with-attachment.md
slug: trailblazer-technology
tags:
- Company
- Insurance
- Insurtech
- Policy Administration
- Claims Management
- Billing
- Ratings
- Underwriting
website: https://trailblazertech.com
---
