---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Feathery Agentic Access
  operation_count: 46
  slug: feathery-agentic-access
  summary_line: 46 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: Team and account management
  name: Feathery Account API
  slug: feathery-account-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: Data hub entry actions
  name: Feathery Data Hubs API
  slug: feathery-data-hubs-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: AI-driven document extraction
  name: Feathery Document Intelligence API
  slug: feathery-document-intelligence-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: PDF and document template management
  name: Feathery Document Templates API
  slug: feathery-document-templates-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: End user management
  name: Feathery End Users API
  slug: feathery-end-users-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: Form creation and management
  name: Feathery Forms API
  slug: feathery-forms-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: Hidden field management
  name: Feathery Hidden Fields API
  slug: feathery-hidden-fields-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: API connector and email logs
  name: Feathery Logs API
  slug: feathery-logs-api
- baseURL: https://api.feathery.io
  baseurl_source: declared
  description: Workspace management
  name: Feathery Workspaces API
  slug: feathery-workspaces-api
artifact_total: 32
collections:
- collection_type: open
  name: Feathery REST Account API
  slug: open-feathery-account-api
- collection_type: open
  name: Feathery REST Account Data Hubs API
  slug: open-feathery-data-hubs-api
- collection_type: open
  name: Feathery REST Account Document Intelligence API
  slug: open-feathery-document-intelligence-api
- collection_type: open
  name: Feathery REST Account Document Templates API
  slug: open-feathery-document-templates-api
- collection_type: open
  name: Feathery REST Account End Users API
  slug: open-feathery-end-users-api
- collection_type: open
  name: Feathery REST Account Forms API
  slug: open-feathery-forms-api
- collection_type: open
  name: Feathery REST Account Hidden Fields API
  slug: open-feathery-hidden-fields-api
- collection_type: open
  name: Feathery REST Account Logs API
  slug: open-feathery-logs-api
- collection_type: open
  name: Feathery REST Account Workspaces API
  slug: open-feathery-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/feathery/agentic-access/feathery-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feathery-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/feathery/security/feathery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feathery-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/feathery/authentication/feathery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feathery-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.feathery.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feathery.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/feathery-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/feathery-forms
- group: company
  title: ''
  type: Blog
  url: https://www.feathery.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feathery.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feathery.io
- group: other
  title: ''
  type: X
  url: https://x.com/feathery_io
- group: commercial
  href: https://artifacts.apis.io/feathery/plans/feathery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feathery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/feathery/rate-limits/feathery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/feathery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/feathery/finops/feathery-finops.yml
  title: ''
  type: FinOps
  url: finops/feathery-finops.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.feathery.io/product-updates
created: '2026-06-13'
description: Feathery is an enterprise form SDK and AI-driven data intake platform offering a REST API for creating multi-step forms, managing field logic, collecting submissions, and integrating with payment, authentication, and financial services systems. Purpose-built for financial services including insurance and wealth management.
examples:
- key_count: 12
  name: Feathery Extraction Run Example
  slug: feathery-extraction-run-example
- key_count: 8
  name: Feathery Form Example
  slug: feathery-form-example
- key_count: 6
  name: Feathery Submission Example
  slug: feathery-submission-example
finops:
- has_sources: false
  method: generated
  name: Feathery Finops
  primary_unit: ''
  service_category: ''
  slug: feathery-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/feathery.png
json_schemas:
- name: Feathery AI Extraction Configuration
  property_count: 8
  slug: feathery-extraction
- name: Feathery Form
  property_count: 8
  slug: feathery-form
- name: Feathery Form Submission
  property_count: 6
  slug: feathery-submission
jsonld:
- class_count: 52
  name: Feathery Context
  property_count: 42
  slug: feathery-context
layout: provider
modified: '2026-06-13'
name: Feathery
nav: Providers
network: true
overview: 'Feathery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Data Hubs API, Document Intelligence API, and 6 more. Tagged areas include Forms, Form Builder, Multi-Step Forms, Document Intelligence, and Artificial Intelligence.


  The Feathery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feathery''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 10 more developer resources.'
plans:
- name: Feathery Plans Pricing
  plan_count: 3
  slug: feathery-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Feathery Rate Limits
  slug: feathery-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Feathery — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: feathery-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 16.6
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 66.4
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/feathery/feathery-2026-06-20T181109.png
security:
- kind: authentication
  name: Feathery Authentication
  slug: feathery-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Feathery Domain Security
  slug: feathery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feathery
tags:
- Forms
- Form Builder
- Multi-Step Forms
- Document Intelligence
- Artificial Intelligence
- Financial Services
- Insurance
- Wealth Management
- E-Signature
- Workflows
- Data Intake
- Submissions
- Payments
- Authentication
website: https://www.feathery.io
---
