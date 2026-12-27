---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/oncolens/security/oncolens-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oncolens-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oncolens/security/oncolens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oncolens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oncolens.com/
- group: company
  title: ''
  type: Blog
  url: https://www.oncolens.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.oncolens.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oncolens.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://signin.oncolens.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OncoLens
- group: auth
  href: https://artifacts.apis.io/oncolens/conformance/oncolens-conformance.yml
  title: ''
  type: Compliance
  url: conformance/oncolens-conformance.yml
- group: design
  href: https://artifacts.apis.io/oncolens/conformance/oncolens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oncolens-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oncolens/llms/oncolens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oncolens-llms.txt
- group: agent
  href: https://artifacts.apis.io/oncolens/well-known/oncolens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oncolens-well-known.yml
- group: auth
  href: https://artifacts.apis.io/oncolens/authentication/oncolens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oncolens-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oncolens/scopes/oncolens-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oncolens-scopes.yml
- group: other
  href: https://artifacts.apis.io/oncolens/well-known/oncolens-login-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/oncolens-login-openid-configuration.json
- group: commercial
  href: https://artifacts.apis.io/oncolens/plans/oncolens-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oncolens-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oncolens/rate-limits/oncolens-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oncolens-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/oncolens/lifecycle/oncolens-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oncolens-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/oncolens/packages/oncolens-packages.yml
  title: ''
  type: Packages
  url: packages/oncolens-packages.yml
- group: design
  href: https://artifacts.apis.io/oncolens/conventions/oncolens-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oncolens-conventions.yml
- group: other
  href: https://artifacts.apis.io/oncolens/privacy/oncolens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oncolens-privacy-policy.yml
created: '2026-08-26'
description: OncoLens is an Atlanta, Georgia based AI-enabled digital healthcare platform for oncology, delivering workflow and analytics software to cancer programs and life science organizations. The platform extracts structured insight from unstructured clinical, pathology and laboratory data in the EMR to power multidisciplinary tumor board and case conference workflow, cancer registry abstraction and casefinding automation, accreditation and quality-metric reporting (CoC, NAPBC, NAPRC, ASCO QOPI), biomarker and precision-medicine tracking, real-world data analytics, and AI-assisted clinical trial matching and patient identification. Through the OncoLens Research Network it connects cancer centers with pharmaceutical and biotech sponsors for real-world data, quality improvement and industry-sponsored trial initiatives. OncoLens reports 220+ cancer centers, 45,000+ multidisciplinary physicians and 5M+ oncology patients under care on the platform. The product is delivered as a customer-facing
  SaaS application behind an Auth0-backed single sign-on; OncoLens publishes no public developer portal, API reference, or machine-readable API contract.
image: https://www.oncolens.com/wp-content/uploads/2022/10/ocl-logo-tm.svg
layout: provider
modified: '2026-08-26'
name: OncoLens
nav: Providers
network: true
overview: 'OncoLens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Cancer Care, and Clinical Trials.


  OncoLens'' developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
plans:
- name: OncoLens Plans Pricing
  plan_count: 0
  slug: oncolens-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: OncoLens Rate Limits
  slug: oncolens-rate-limits
scopes:
- name: OncoLens Scopes
  scope_count: 14
  slug: oncolens-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oncolens/oncolens-2026-09-02T150840.png
security:
- kind: authentication
  name: OncoLens Authentication
  slug: oncolens-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: OncoLens Domain Security
  slug: oncolens-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OncoLens Trust Center
  slug: oncolens-trust-center
  summary_line: SOC 2, HIPAA, SOC 3, ISO 27001, HITRUST, PCI DSS, FedRAMP
slug: oncolens
tags:
- Company
- Healthcare
- Oncology
- Cancer Care
- Clinical Trials
- Health Data
- Real-World Data
- Artificial Intelligence
- Analytics
- Clinical Workflow
- Cancer Registry
- Life Sciences
- Software-as-a-Service
website: https://www.oncolens.com/
---
