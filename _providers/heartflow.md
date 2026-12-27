---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: false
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
    rate_limit_signal: documented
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
- description: Production REST API behind the Heartflow One platform, observed live at https://api.heartflow.net. Every probed route answers with the Django REST Framework challenge {"detail":"Authentication credent
  name: Heartflow One Platform API
  slug: heartflow-one-platform-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/heartflow/security/heartflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heartflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heartflow/security/heartflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heartflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heartflow.com/
- group: operate
  title: ''
  type: Support
  url: https://www.heartflow.com/heartflow-one/support/
- group: company
  title: ''
  type: Blog
  url: https://www.heartflow.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeartFlow
- group: start
  title: ''
  type: Login
  url: https://app.heartflow.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heartflow.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heartflow.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/heartflow/conformance/heartflow-conformance.yml
  title: ''
  type: Compliance
  url: conformance/heartflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/heartflow/conformance/heartflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heartflow-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/heartflow/plans/heartflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heartflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heartflow/rate-limits/heartflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heartflow-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/heartflow/packages/heartflow-packages.yml
  title: ''
  type: Packages
  url: packages/heartflow-packages.yml
- group: agent
  href: https://artifacts.apis.io/heartflow/llms/heartflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heartflow-llms.txt
- group: design
  href: https://artifacts.apis.io/heartflow/lifecycle/heartflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heartflow-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/heartflow/terms/heartflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heartflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heartflow/privacy/heartflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heartflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heartflow/eligibility/heartflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heartflow-eligibility.yml
coverage:
  checked: '2026-08-22'
  detail: Heartflow runs a live Django REST Framework API at api.heartflow.net whose every route, including the mounted /swagger/ and /redoc/ reference pages, answers 403 "Authentication credentials were not provided.", and its documentation host docs.heartflow.net is a CloudFront distribution gated by signed cookies that returns 403 MissingKey on every path, so the contract exists but is issued only to contracted institutional customers.
  evidence:
  - status: 403
    url: https://api.heartflow.net/api/v1/
  - status: 403
    url: https://api.heartflow.net/swagger/
  - status: 403
    url: https://docs.heartflow.net/openapi.json
  - status: 404
    url: https://api.heartflow.net/openapi.json
  - status: 404
    url: https://www.heartflow.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: 'Heartflow, Inc. (Nasdaq: HTFL) is a healthcare technology company founded in 2010 and headquartered in San Francisco, California. Its Heartflow One platform applies AI to coronary computed tomography angiography (CCTA) to non-invasively diagnose and manage coronary artery disease, bundling Roadmap Analysis, FFRct Analysis, Plaque Analysis, Plaque Staging and the PCI Navigator, and delivering results back into hospital PACS and EMR systems. More than 650,000 patients have been analyzed across 1,800+ institutions. Heartflow runs a production REST API at api.heartflow.net and customer documentation at docs.heartflow.net, but both are authenticated: there is no public developer program, no published OpenAPI, and no self-serve signup.'
image: https://www.heartflow.com/wp-content/uploads/2025/01/heartflow_logo_white.svg
layout: provider
modified: '2026-08-22'
name: HeartFlow
nav: Providers
network: true
overview: 'HeartFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Imaging, Artificial Intelligence, and Cardiology.


  HeartFlow''s developer surface includes support, engineering blog, and 17 more developer resources.'
plans:
- name: HeartFlow Plans Pricing
  plan_count: 0
  slug: heartflow-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: HeartFlow Rate Limits
  slug: heartflow-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heartflow/heartflow-2026-09-02T145714.png
security:
- kind: authentication
  name: HeartFlow Authentication
  slug: heartflow-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: HeartFlow Domain Security
  slug: heartflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HeartFlow Trust Center
  slug: heartflow-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO 13485:2016, HITRUST, HIPAA, GDPR, CCPA
slug: heartflow
tags:
- Company
- Healthcare
- Medical Imaging
- Artificial Intelligence
- Cardiology
- Diagnostics
- Medical Devices
- Radiology
- Clinical Decision Support
- Machine Learning
website: https://www.heartflow.com/
---
