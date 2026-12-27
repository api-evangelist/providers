---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kangarootime/plans/kangarootime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kangarootime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kangarootime/rate-limits/kangarootime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kangarootime-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://kangarootime.com/blog/feed
- group: company
  title: ''
  type: Website
  url: https://kangarootime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.kangarootime.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://help.kangarootime.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://kangarootime.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kangarootime.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.kangarootime.com/hc/en-us/sections/42065337030932-Release-Notes
- group: start
  title: ''
  type: Login
  url: https://k2.kangarootime.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kangarootime.com/kangarootime-end-user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kangarootime.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/kangarootime/terms/kangarootime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kangarootime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kangarootime/privacy/kangarootime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kangarootime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kangarootime/eligibility/kangarootime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kangarootime-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kangarootime/ai-preferences/kangarootime-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kangarootime-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kangarootime/data-license/kangarootime-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kangarootime-data-license.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kangarootime1
- group: design
  href: https://artifacts.apis.io/kangarootime/data-model/kangarootime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kangarootime-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kangarootime/changelog/kangarootime-changelog.yml
  title: Kangarootime release notes (harvested)
  type: ChangeLog
  url: changelog/kangarootime-changelog.yml
- group: design
  href: https://artifacts.apis.io/kangarootime/lifecycle/kangarootime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kangarootime-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kangarootime/conventions/kangarootime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kangarootime-conventions.yml
- group: design
  href: https://artifacts.apis.io/kangarootime/conformance/kangarootime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kangarootime-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kangarootime/security/kangarootime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kangarootime-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kangarootime/plans/kangarootime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kangarootime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kangarootime/rate-limits/kangarootime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kangarootime-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/kangarootime/llms/kangarootime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kangarootime-llms.txt
- group: build
  href: https://artifacts.apis.io/kangarootime/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
coverage:
  checked: '2026-08-23'
  detail: Kangarootime runs no developer program at all - api., developer. and docs. subdomains are NXDOMAIN, the 311-URL sitemap contains no developer or API page, the help centre returns zero articles for "webhook", and six package registries return zero results; its only originating integration surface is Data Feeds, a daily bulk file export to a customer-owned S3/Azure/GCS bucket configured inside the app rather than any callable API.
  evidence:
  - status: 404
    url: https://kangarootime.com/openapi.json
  - status: 404
    url: https://kangarootime.com/.well-known/api-catalog
  - status: 404
    url: https://kangarootime.com/pricing
  - status: 200
    url: https://data-feed.kangarootime.com/
  - status: 200
    url: https://help.kangarootime.com/hc/en-us/articles/45717303390356-Kangarootime-Data-Feed-User-Guide
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: Kangarootime is a cloud-based childcare and early-education management platform for single-site and multi-location centers, franchises and after-school programs. The product covers enrollment and lead management, family and staff records, classroom and rooming, attendance and check-in/out kiosks, curriculum and lesson planning, parent communication, tuition billing, subsidy administration and integrated payment processing, plus reporting dashboards (Insights) and an educator training LMS. Kangarootime publishes no public REST, GraphQL or SOAP API and runs no developer program; its customer-facing data integration surface is "Data Feeds", a configurable daily bulk export of the platform's 63-table dimensional warehouse schema to a customer-owned AWS S3, Azure Blob or Google Cloud Storage bucket in CSV, JSON/NDJSON, Parquet or XLSX, with the table and domain-model reference published openly at data-feed.kangarootime.com.
image: https://kangarootime.com/wp-content/uploads/2023/03/kangarootime_vector_color_logo.svg
layout: provider
modified: '2026-10-06'
name: Kangarootime
nav: Providers
network: true
overview: 'Kangarootime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Early Childhood Education, Education, and Child Care Management.


  Kangarootime''s developer surface includes documentation, support, engineering blog, changelog, and 24 more developer resources.'
plans:
- name: Kangarootime Plans Pricing
  plan_count: 0
  slug: kangarootime-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Kangarootime Rate Limits
  slug: kangarootime-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kangarootime/kangarootime-2026-09-02T150018.png
security:
- kind: domain-security
  name: Kangarootime Domain Security
  slug: kangarootime-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kangarootime
tags:
- Company
- Childcare
- Early Childhood Education
- Education
- Child Care Management
- Enrollment
- Billing
- Payments
- Attendance
- Parent Communication
- Staff Management
- Business Intelligence
- Data Feed
- Software-as-a-Service
website: https://kangarootime.com/
---
