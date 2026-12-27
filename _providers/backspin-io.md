---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Backspin Agentic Access
  operation_count: 7
  slug: backspin-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://app.backspin.io/v1
  baseurl_source: declared
  description: Read-only REST API for searching open job postings sourced from employers' own applicant tracking systems, counting matches, fetching single jobs and companies, and syncing with a changes feed and a c
  name: Backspin Jobs API
  slug: backspin-jobs-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/backspin-io/integrations/backspin-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/backspin-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/backspin-io/agentic-access/backspin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backspin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/backspin-io/rate-limits/backspin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backspin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backspin-io/plans/backspin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backspin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/rules/backspin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/backspin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/json-ld/backspin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/backspin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/backspin-io/vocabulary/backspin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/backspin-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/data-model/backspin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/backspin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/conventions/backspin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/backspin-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://backspin.io/docs/versioning/
- group: design
  href: https://artifacts.apis.io/backspin-io/lifecycle/backspin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/backspin-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/errors/backspin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/backspin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/backspin-io/conformance/backspin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backspin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/backspin-io/llms/backspin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backspin-io-llms.txt
- group: other
  href: https://artifacts.apis.io/backspin-io/hosts/backspin-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backspin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/backspin-io/vendors/backspin-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backspin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/backspin-io/authentication/backspin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backspin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/backspin-io/security/backspin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backspin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backspin.io
- group: docs
  title: ''
  type: Documentation
  url: https://backspin.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://backspin.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://backspin.io/docs/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://backspin.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://backspin.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://backspin.io/sign-in/
- group: start
  title: ''
  type: SignUp
  url: https://backspin.io/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backspin.io/legal/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backspin.io/legal/terms
- group: design
  title: ''
  type: Versioning
  url: https://backspin.io/docs/versioning/
created: '2026-12-16'
description: Backspin delivers job postings read straight from US employers' own applicant tracking systems (Workday, Oracle, SAP SuccessFactors, iCIMS, Greenhouse, Lever, Ashby and others) and keeps them in sync for job boards. Its read-only Jobs API lets a board search open jobs, look up companies, and follow a changes feed and a closed-jobs feed to keep its own database current, alongside CSV downloads and job feed URLs for job board software.
image: https://backspin.io/og.png
json_schemas:
- name: ChangesPage
  property_count: 3
  slug: backspin-io-changes-page
- name: ClosedPage
  property_count: 3
  slug: backspin-io-closed-page
- name: CompanyProfile
  property_count: 22
  slug: backspin-io-company-profile
- name: Job
  property_count: 46
  slug: backspin-io-job
- name: JobsPage
  property_count: 3
  slug: backspin-io-jobs-page
- name: Total
  property_count: 2
  slug: backspin-io-total
jsonld:
- class_count: 32
  name: Backspin Io Context
  property_count: 129
  slug: backspin-io-context
layout: provider
modified: '2026-12-16'
name: Backspin
nav: Providers
network: true
overview: 'Backspin publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Jobs API. Tagged areas include Company, Job, Job Board, Recruiting, and Job Postings.


  The Backspin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Backspin''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Backspin Plans Pricing
  plan_count: 5
  slug: backspin-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: Backspin Rate Limits
  slug: backspin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Backspin API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: backspin-io-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.8
      score: 20.4
      weight: 0.15
    base: 56.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Backspin Authentication
  slug: backspin-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Backspin Domain Security
  slug: backspin-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: backspin-io
tags:
- Company
- Job
- Job Board
- Recruiting
- Job Postings
- Applicant Tracking Systems
- Human Resources
website: https://backspin.io
---
