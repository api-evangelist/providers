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
    agent_skills: verified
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Streamlit Agentic Access
  operation_count: 8
  slug: streamlit-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: 'The Streamlit Python library API provides a rich set of functions for building interactive data applications. Organized by activity type: display data (st.write, st.dataframe, st.table), input widgets'
  name: Streamlit Python API
  slug: streamlit-python-api
- baseURL: https://api.streamlit.io/v1
  baseurl_source: declared
  description: Manage Streamlit applications deployed on Community Cloud. Deploy, list, restart, and delete apps connected to GitHub repositories.
  name: Streamlit Apps API
  slug: streamlit-apps-api
- baseURL: https://api.streamlit.io/v1
  baseurl_source: declared
  description: Manage secrets for Streamlit applications. Secrets are environment variables securely injected into the application at runtime via st.secrets.
  name: Streamlit Secrets API
  slug: streamlit-secrets-api
- baseURL: https://api.streamlit.io/v1
  baseurl_source: declared
  description: Manage Streamlit Community Cloud workspaces and their settings.
  name: Streamlit Workspaces API
  slug: streamlit-workspaces-api
artifact_total: 22
collections:
- collection_type: open
  name: Streamlit Community Cloud Apps API
  slug: open-streamlit-apps-api
- collection_type: open
  name: Streamlit Community Cloud API
  slug: open-streamlit-cloud
- collection_type: open
  name: Streamlit Community Cloud Apps Secrets API
  slug: open-streamlit-secrets-api
- collection_type: open
  name: Streamlit Community Cloud Apps Workspaces API
  slug: open-streamlit-workspaces-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/streamlit/overview
- group: commercial
  href: https://artifacts.apis.io/streamlit/plans/streamlit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streamlit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/streamlit/rate-limits/streamlit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streamlit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/streamlit/finops/streamlit-finops.yml
  title: ''
  type: FinOps
  url: finops/streamlit-finops.yml
- group: other
  href: https://artifacts.apis.io/streamlit/capabilities/streamlit-capability-edges.yml
  title: Streamlit Business Capability Map
  type: CapabilityMap
  url: capabilities/streamlit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/streamlit/agentic-access/streamlit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamlit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/streamlit/security/streamlit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/streamlit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/streamlit/security/streamlit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamlit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/streamlit/authentication/streamlit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamlit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/streamlit
- group: company
  title: ''
  type: Website
  url: https://streamlit.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streamlit.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/streamlit/streamlit
- group: operate
  title: ''
  type: Forums
  url: https://discuss.streamlit.io
- group: company
  title: ''
  type: Blog
  url: https://blog.streamlit.io
- group: other
  title: ''
  type: Gallery
  url: https://streamlit.io/gallery
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.streamlit.io/develop/quick-reference/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamlit.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamlit.io/privacy-policy
- group: start
  title: ''
  type: Signup
  url: https://share.streamlit.io/signup
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/streamlit/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/streamlit/refs/heads/main/openapi/streamlit-cloud-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/streamlit/refs/heads/main/json-schema/streamlit-app-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/streamlit/refs/heads/main/json-ld/streamlit-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.streamlit.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/streamlit/terms/streamlit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/streamlit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/streamlit/compliance/streamlit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/streamlit-compliance.yml
- group: other
  href: https://artifacts.apis.io/streamlit/eligibility/streamlit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/streamlit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/streamlit/ai-preferences/streamlit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/streamlit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/streamlit/data-license/streamlit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/streamlit-data-license.yml
created: '2025-02-12'
description: Streamlit is an open-source Python framework that makes it easy to build and share beautiful, custom web apps for machine learning and data science. With Streamlit, you can turn data scripts into shareable web applications in minutes without needing front-end experience. Streamlit Community Cloud provides free hosting for Streamlit apps directly from GitHub repositories. The framework offers a Python API for displaying data, creating interactive widgets, caching computation, and connecting to databases and APIs.
examples:
- key_count: 2
  name: Streamlit Deploy App Example
  slug: streamlit-deploy-app-example
- key_count: 2
  name: Streamlit List Apps Example
  slug: streamlit-list-apps-example
finops:
- has_sources: false
  method: generated
  name: Streamlit Finops
  primary_unit: request
  service_category: API
  slug: streamlit-finops
  template: true
image: https://streamlit.io/images/brand/streamlit-mark-color.png
json_schemas:
- name: Streamlit Community Cloud App
  property_count: 10
  slug: streamlit-app
json_structures:
- name: Streamlit App Structure
  property_count: 0
  slug: streamlit-app-structure
jsonld:
- class_count: 0
  name: Streamlit Context
  property_count: 2
  slug: streamlit-context
layout: provider
modified: '2026-05-19'
name: Streamlit
nav: Providers
network: true
overview: 'Streamlit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Apps API, Secrets API, Workspaces API, and 1 more. Tagged areas include Data Science, Machine Learning, Open Source, Python, and Web Applications.


  The Streamlit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Streamlit''s developer surface includes authentication, documentation, GitHub presence, engineering blog, changelog, signup flow, and 24 more developer resources.'
plans:
- name: Streamlit Plans Pricing
  plan_count: 3
  slug: streamlit-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Streamlit Rate Limits
  slug: streamlit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Streamlit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: streamlit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Streamlit API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: streamlit-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 31
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 29.1
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streamlit/streamlit-2026-06-20T194618.png
security:
- kind: authentication
  name: Streamlit Authentication
  slug: streamlit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Streamlit Domain Security
  slug: streamlit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Streamlit Trust Center
  slug: streamlit-trust-center
  summary_line: SOC 2, ISO 27001
slug: streamlit
tags:
- Data Science
- Machine Learning
- Open Source
- Python
- Web Applications
website: https://streamlit.io
---
