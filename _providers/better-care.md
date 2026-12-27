---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Better Platform''s clinical data repository exposes the openEHR ITS-REST API (EHR, COMPOSITION, DIRECTORY, CONTRIBUTION, TEMPLATE/definition and QUERY/AQL resources) plus Better''s own web-template and '
  name: Better Platform openEHR REST API
  slug: better-platform-openehr-rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/better-care/security/better-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.better.care/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.better.care/studio/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.better.care/studio/start-here/studio-setup
- group: operate
  title: ''
  type: Support
  url: https://docs.better.care/studio/welcome/resources-and-community
- group: company
  title: ''
  type: Blog
  url: https://www.better.care/category/blog-en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/better-care
- group: start
  title: ''
  type: SignUp
  url: https://studio.better.care/registration
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.better.care/privacy-cookies/
- group: auth
  title: ''
  type: Compliance
  url: https://www.better.care/certifications/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.better.care/studio/release-notes/release-3-17
- group: operate
  href: https://artifacts.apis.io/better-care/changelog/better-care-changelog.yml
  title: Better Studio release notes (structured)
  type: ChangeLog
  url: changelog/better-care-changelog.yml
- group: build
  href: https://artifacts.apis.io/better-care/packages/better-care-packages.yml
  title: ''
  type: Packages
  url: packages/better-care-packages.yml
- group: build
  href: https://artifacts.apis.io/better-care/packages/better-care-packages.yml
  title: ''
  type: SDKs
  url: packages/better-care-packages.yml
- group: agent
  href: https://artifacts.apis.io/better-care/llms/better-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/better-care-llms.txt
- group: agent
  href: https://artifacts.apis.io/better-care/llms/better-care-marketplace-llms.txt
  title: Better Marketplace llms.txt
  type: LLMsTxt
  url: llms/better-care-marketplace-llms.txt
- group: design
  href: https://artifacts.apis.io/better-care/conformance/better-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/better-care-conformance.yml
- group: auth
  href: https://artifacts.apis.io/better-care/authentication/better-care-authentication.yml
  title: ''
  type: Authentication
  url: authentication/better-care-authentication.yml
- group: design
  href: https://artifacts.apis.io/better-care/lifecycle/better-care-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/better-care-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.better.care/studio/release-notes/release-3-17
- group: design
  href: https://artifacts.apis.io/better-care/components/better-care-components.yml
  title: ''
  type: Components
  url: components/better-care-components.yml
- group: design
  href: https://artifacts.apis.io/better-care/conventions/better-care-conventions.yml
  title: ''
  type: Conventions
  url: conventions/better-care-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/better-care/plans/better-care-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/better-care-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/better-care/rate-limits/better-care-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/better-care-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/better-care/privacy/better-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-care-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/better-care/deprecation/better-care-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/better-care-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/better-care/compliance/better-care-compliance.yml
  title: ''
  type: Attestations
  url: compliance/better-care-compliance.yml
created: '2026-09-02'
description: Better (formerly Marand, Ljubljana, Slovenia) is a digital-health vendor whose products are built on openEHR, the open standard for vendor-neutral, computable clinical data. Better Platform is an openEHR-compliant clinical data repository (CDR) and operational data repository that exposes the openEHR ITS-REST API together with AQL (Archetype Query Language) for querying stored compositions. Better Studio is the low-code environment used to build clinical forms, AQL queries, JavaScript views, ETL pipelines and data connectors against that platform; Better Meds is an ePMA for medication management; Better Design System and the Better Marketplace supply reusable widgets, forms and bundles. Better publishes its core openEHR reference libraries — web-template, ehr-common and the openEHR REST conformance test suite — as Apache-2.0 open source on GitHub and Maven Central, but the Better Platform API reference itself is served behind Microsoft Entra single sign-on.
image: https://www.better.care/wp-content/uploads/2024/01/Better-Logo-Blue-Icon.svg
layout: provider
modified: '2026-09-02'
name: Better
nav: Providers
network: true
overview: 'Better is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, openEHR, and Electronic Health Records.


  Better''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, changelog, authentication, and 20 more developer resources.'
plans:
- name: Better Plans Pricing
  plan_count: 0
  slug: better-care-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Better Rate Limits
  slug: better-care-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.31
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovenia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better-care/better-care-2026-10-11T102017.png
security:
- kind: authentication
  name: Better Authentication
  slug: better-care-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Better Domain Security
  slug: better-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better-care
tags:
- Company
- Health
- Healthcare
- openEHR
- Electronic Health Records
- Clinical Data
- Interoperability
- FHIR
- Medication Management
- Digital Health
- Low-Code
- AQL
- Slovenia
website: https://www.better.care/
---
