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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    pagination_ratio: false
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Cognito Forms Agentic Access
  operation_count: 17
  slug: cognito-forms-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 1
apis:
- baseURL: https://www.cognitoforms.com/api
  baseurl_source: declared
  description: The Entries API from Cognito Forms — 5 operation(s) for entries.
  name: Cognito Forms Entries API
  slug: cognito-forms-entries-api
- baseURL: https://www.cognitoforms.com/api
  baseurl_source: declared
  description: The Files API from Cognito Forms — 2 operation(s) for files.
  name: Cognito Forms Files API
  slug: cognito-forms-files-api
- baseURL: https://www.cognitoforms.com/api
  baseurl_source: declared
  description: The Forms API from Cognito Forms — 3 operation(s) for forms.
  name: Cognito Forms API
  slug: cognito-forms-forms-api
- baseURL: https://www.cognitoforms.com/api
  baseurl_source: declared
  description: The Webhooks API from Cognito Forms — 4 operation(s) for webhooks.
  name: Cognito Forms Webhooks API
  slug: cognito-forms-webhooks-api
- baseURL: https://www.cognitoforms.com/api
  baseurl_source: declared
  description: The OData API from Cognito Forms — 1 operation(s) for odata.
  name: Cognito Forms O Data API
  slug: cognito-forms-odata-api
artifact_total: 27
collections:
- collection_type: open
  name: Cognito Forms Entries API
  slug: open-cognito-forms-entries-api
- collection_type: open
  name: Cognito Forms Entries Files API
  slug: open-cognito-forms-files-api
- collection_type: open
  name: Cognito Entries Forms API
  slug: open-cognito-forms-forms-api
- collection_type: open
  name: Cognito Forms Entries OData API
  slug: open-cognito-forms-odata-api
- collection_type: open
  name: Cognito Forms Entries Webhooks API
  slug: open-cognito-forms-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/cognito-forms/capabilities/cognito-forms-capability-edges.yml
  title: Cognito Forms Business Capability Map
  type: CapabilityMap
  url: capabilities/cognito-forms-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cognito-forms/agentic-access/cognito-forms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cognito-forms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cognito-forms/security/cognito-forms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognito-forms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cognito-forms/authentication/cognito-forms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cognito-forms-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cognito-forms/scopes/cognito-forms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cognito-forms-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.cognitoforms.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cognitoforms.com/support/475/data-integration/cognito-forms-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cognitoforms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cognito-forms
- group: company
  title: ''
  type: Blog
  url: https://www.cognitoforms.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cognitoforms.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://x.com/CognitoStatus
- group: other
  title: ''
  type: X
  url: https://twitter.com/cognitoforms
- group: commercial
  href: https://artifacts.apis.io/cognito-forms/plans/cognito-forms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cognito-forms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cognito-forms/rate-limits/cognito-forms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cognito-forms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cognito-forms/finops/cognito-forms-finops.yml
  title: ''
  type: FinOps
  url: finops/cognito-forms-finops.yml
created: '2026-06-13'
description: Cognito Forms is an online form builder with a REST API for managing forms, retrieving entries, updating submissions, and integrating form data into business applications. The API uses API key bearer token authentication and supports operations for forms, entries, and documents, with OData support for analytics tool integration.
examples:
- key_count: 3
  name: Create Entry Example
  slug: create-entry-example
- key_count: 3
  name: Get Forms Example
  slug: get-forms-example
- key_count: 3
  name: Import Entries Example
  slug: import-entries-example
finops:
- has_sources: false
  method: generated
  name: Cognito Forms Finops
  primary_unit: ''
  service_category: ''
  slug: cognito-forms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cognito-forms.png
json_schemas:
- name: Error
  property_count: 4
  slug: error
- name: FileDataRef
  property_count: 6
  slug: file-data-ref
- name: FormAvailability
  property_count: 3
  slug: form-availability
- name: FormReference
  property_count: 2
  slug: form-reference
- name: ImportStatus
  property_count: 7
  slug: import-status
jsonld:
- class_count: 11
  name: Cognito Forms Context
  property_count: 23
  slug: cognito-forms-context
layout: provider
modified: '2026-09-16'
name: Cognito Forms
nav: Providers
network: true
overview: 'Cognito Forms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Entries API, Files API, and 3 more. Tagged areas include Forms, Form Builder, Form Entries, Workflow Automation, and Data Collection.


  The Cognito Forms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cognito Forms'' developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Cognito Forms Plans Pricing
  plan_count: 4
  slug: cognito-forms-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Cognito Forms Rate Limits
  slug: cognito-forms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cognito Forms — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cognito-forms-jsonschema-spectral-rules
scopes:
- name: Cognito Forms Scopes
  scope_count: 1
  slug: cognito-forms-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 62.8
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cognito-forms/cognito-forms-2026-06-20T174716.png
security:
- kind: authentication
  name: Cognito Forms Authentication
  slug: cognito-forms-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cognito Forms Domain Security
  slug: cognito-forms-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cognito-forms
tags:
- Forms
- Form Builder
- Form Entries
- Workflow Automation
- Data Collection
- OData
website: https://www.cognitoforms.com
---
