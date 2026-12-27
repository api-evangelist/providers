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
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: FormAssembly Agentic Access
  operation_count: 25
  slug: formassembly-agentic-access
  summary_line: 25 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Manage aggregated statistics and counters for forms
  name: FormAssembly Aggregates API
  slug: formassembly-aggregates-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Manage integrations (Salesforce, etc.) attached to forms
  name: FormAssembly Connectors API
  slug: formassembly-connectors-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Manage custom reusable form element types
  name: FormAssembly Form Elements API
  slug: formassembly-form-elements-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Create, read, update, and delete form definitions
  name: FormAssembly Forms API
  slug: formassembly-forms-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Export and manage form submission responses
  name: FormAssembly Responses API
  slug: formassembly-responses-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: Manage CSS themes applied to forms
  name: FormAssembly Themes API
  slug: formassembly-themes-api
- baseURL: https://app.formassembly.com/api_v1
  baseurl_source: declared
  description: OAuth2 authorization code flow for obtaining access tokens
  name: FormAssembly O Auth2 API
  slug: formassembly-oauth2-api
artifact_total: 41
collections:
- collection_type: postman
  name: FormAssembly REST Admin API
  slug: postman-formassembly-admin-api
- collection_type: postman
  name: FormAssembly REST Admin Aggregates API
  slug: postman-formassembly-aggregates-api
- collection_type: postman
  name: FormAssembly REST Admin Connectors API
  slug: postman-formassembly-connectors-api
- collection_type: postman
  name: FormAssembly REST Admin Form Elements API
  slug: postman-formassembly-form-elements-api
- collection_type: postman
  name: FormAssembly REST Admin Forms API
  slug: postman-formassembly-forms-api
- collection_type: postman
  name: FormAssembly REST Admin OAuth2 API
  slug: postman-formassembly-oauth2-api
- collection_type: postman
  name: FormAssembly REST Admin Responses API
  slug: postman-formassembly-responses-api
- collection_type: postman
  name: FormAssembly REST Admin Themes API
  slug: postman-formassembly-themes-api
- collection_type: open
  name: FormAssembly REST Admin API
  slug: open-formassembly-admin-api
- collection_type: open
  name: FormAssembly REST Admin Aggregates API
  slug: open-formassembly-aggregates-api
- collection_type: open
  name: FormAssembly REST Admin Connectors API
  slug: open-formassembly-connectors-api
- collection_type: open
  name: FormAssembly REST Admin Form Elements API
  slug: open-formassembly-form-elements-api
- collection_type: open
  name: FormAssembly REST Admin Forms API
  slug: open-formassembly-forms-api
- collection_type: open
  name: FormAssembly REST Admin OAuth2 API
  slug: open-formassembly-oauth2-api
- collection_type: open
  name: FormAssembly REST Admin Responses API
  slug: open-formassembly-responses-api
- collection_type: open
  name: FormAssembly REST Admin Themes API
  slug: open-formassembly-themes-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/formassembly/overview
- group: agent
  href: https://artifacts.apis.io/formassembly/agentic-access/formassembly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formassembly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formassembly/security/formassembly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formassembly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formassembly/security/formassembly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formassembly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formassembly/authentication/formassembly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formassembly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formassembly/scopes/formassembly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formassembly-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.formassembly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.formassembly.com/help/working-with-the-formassembly-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/formassembly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formassembly
- group: company
  title: ''
  type: Blog
  url: https://www.formassembly.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.formassembly.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.formassembly.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/FormAssembly
- group: commercial
  href: https://artifacts.apis.io/formassembly/plans/formassembly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formassembly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formassembly/rate-limits/formassembly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formassembly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formassembly/finops/formassembly-finops.yml
  title: ''
  type: FinOps
  url: finops/formassembly-finops.yml
- group: design
  href: https://artifacts.apis.io/formassembly/vocabulary/formassembly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formassembly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formassembly/json-ld/formassembly-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/formassembly-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/formassembly/grok-build-cursor
created: 2026-06-13
description: FormAssembly is an enterprise form and data collection platform with a REST API for managing forms, exporting submission data, handling Salesforce integrations, and building compliant data collection workflows. The API supports OAuth2 authentication and enables programmatic access to forms, responses, themes, connectors, and account components across cloud, enterprise, and government deployment environments.
examples:
- key_count: 7
  name: FormAssembly Connector Example
  slug: formassembly-connector-example
- key_count: 5
  name: FormAssembly Form Example
  slug: formassembly-form-example
- key_count: 1
  name: FormAssembly Response Export Example
  slug: formassembly-response-export-example
finops:
- has_sources: true
  method: derived
  name: FormAssembly Finops
  primary_unit: ''
  service_category: ''
  slug: formassembly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formassembly.png
json_schemas:
- name: FormAssembly Connector
  property_count: 7
  slug: formassembly-connector
- name: FormAssembly Form
  property_count: 5
  slug: formassembly-form
- name: FormAssembly Response
  property_count: 4
  slug: formassembly-response
- name: FormAssembly Theme
  property_count: 3
  slug: formassembly-theme
jsonld:
- class_count: 10
  name: Formassembly Context
  property_count: 34
  slug: formassembly-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.formassembly.com over HTTP.
  name: FormAssembly MCP Server
  slug: formassembly
modified: '2026-06-13'
name: FormAssembly
nav: Providers
network: true
overview: 'FormAssembly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Aggregates API, Connectors API, Form Elements API, and 4 more. Tagged areas include Forms, Data Collection, Salesforce, Enterprise, and HIPAA.


  The FormAssembly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FormAssembly''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: FormAssembly Plans Pricing
  plan_count: 4
  slug: formassembly-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: FormAssembly Rate Limits
  slug: formassembly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FormAssembly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: formassembly-jsonschema-spectral-rules
scopes:
- name: FormAssembly Scopes
  scope_count: 0
  slug: formassembly-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 13.3
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 23.5
    contract_quality: 59.7
    developer_ergonomics: 34.2
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formassembly/formassembly-2026-06-20T181430.png
security:
- kind: authentication
  name: FormAssembly Authentication
  slug: formassembly-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: FormAssembly Domain Security
  slug: formassembly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: FormAssembly Trust Center
  slug: formassembly-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, GDPR
slug: formassembly
tags:
- Forms
- Data Collection
- Salesforce
- Enterprise
- HIPAA
- Compliance
- Government
- FedRAMP
- Workflows
- E-Signature
website: https://www.formassembly.com/
---
