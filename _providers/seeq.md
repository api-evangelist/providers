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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Seeq Server exposes a REST API on each customer-hosted or Seeq-hosted server instance; the public documentation covers SPy, the Python module that calls it through the official `seeq` SDK package ("Th
  name: Seeq API
  slug: seeq-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/seeq/hosts/seeq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seeq-hosts.yml
- group: build
  href: https://artifacts.apis.io/seeq/integrations/seeq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/seeq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/seeq/vendors/seeq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seeq-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.seeq.com/company/team/
- group: company
  title: ''
  type: Website
  url: https://www.seeq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://python-docs.seeq.com/
- group: operate
  title: ''
  type: Support
  url: https://support.seeq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.seeq.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seeq.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seeq.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.seeq.com/
- group: auth
  href: https://artifacts.apis.io/seeq/security/seeq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/seeq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/seeq/security/seeq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seeq-domain-security.yml
- group: build
  href: https://artifacts.apis.io/seeq/packages/seeq-packages.yml
  title: ''
  type: Packages
  url: packages/seeq-packages.yml
- group: build
  href: https://artifacts.apis.io/seeq/packages/seeq-packages.yml
  title: ''
  type: SDKs
  url: packages/seeq-packages.yml
- group: auth
  href: https://artifacts.apis.io/seeq/authentication/seeq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seeq-authentication.yml
- group: design
  href: https://artifacts.apis.io/seeq/conformance/seeq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seeq-conformance.yml
- group: operate
  href: https://artifacts.apis.io/seeq/changelog/seeq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seeq-changelog.yml
- group: design
  href: https://artifacts.apis.io/seeq/lifecycle/seeq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seeq-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/seeq/llms/seeq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seeq-llms.txt
- group: commercial
  href: https://artifacts.apis.io/seeq/terms/seeq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seeq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seeq/privacy/seeq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seeq-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/seeq/ai-preferences/seeq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seeq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seeq/data-license/seeq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seeq-data-license.yml
coverage:
  checked: '2026-12-03'
  detail: Seeq's public docs (python-docs.seeq.com) document only the SPy Python layer and its seeq SDK, whose generated client ships with no OpenAPI document and a localhost default host; the REST reference lives on each customer's own Seeq Server, so no public contract exists to save or generate from.
  evidence:
  - status: 200
    url: https://python-docs.seeq.com/
  - status: 200
    url: https://python-docs.seeq.com/spy_markdown_docs.tar.gz
  - status: 200
    url: https://pypi.org/pypi/seeq/json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Seeq is an industrial analytics, machine learning and AI software company (Seattle, WA; backed by Insight Partners) serving process manufacturing industries such as oil & gas, chemicals, pharmaceuticals & life sciences, mining & metals, power & utilities, food & beverage and semiconductors. The Seeq AI Platform combines operational time-series data with employee expertise and historical context to speed investigation, monitoring and decision-making. Programmatic access is through the Seeq Server REST API (served per instance at /api with an interactive Swagger surface) and the official Python modules `seeq` and `seeq-spy` (SPy), which offer Pandas/NumPy/Jupyter-optimized functions for searching, pulling, pushing and calculating on signals, conditions and asset models via Seeq Data Lab.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seeq.png
layout: provider
modified: '2026-07-21'
name: Seeq
nav: Providers
network: true
overview: 'Seeq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Industrial Analytics, Time Series, and Machine Learning.


  Seeq''s developer surface includes documentation, support, engineering blog, authentication, changelog, and 19 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seeq/seeq-2026-09-02T154755.png
security:
- kind: authentication
  name: Seeq Authentication
  slug: seeq-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Seeq Domain Security
  slug: seeq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Seeq Trust Center
  slug: seeq-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: seeq
tags:
- Company
- Manufacturing
- Industrial Analytics
- Time Series
- Machine Learning
- Artificial Intelligence
- Process Manufacturing
- Data Analytics
- Industrial
website: https://www.seeq.com/
---
