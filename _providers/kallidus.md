---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/kallidus/hosts/kallidus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kallidus-hosts.yml
- group: other
  href: https://artifacts.apis.io/kallidus/vendors/kallidus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kallidus-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.kallidus.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kallidus.com/
- group: auth
  href: https://artifacts.apis.io/kallidus/security/kallidus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kallidus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kallidus.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kallidus.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kallidus.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kallidus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kallidus.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kallidus.com/resources/kallidus-pricing-and-packages/
- group: commercial
  href: https://artifacts.apis.io/kallidus/terms/kallidus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kallidus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kallidus/privacy/kallidus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kallidus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kallidus/eligibility/kallidus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kallidus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kallidus/data-license/kallidus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kallidus-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The Kallidus website provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://www.kallidus.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Kallidus provides cloud‑based learning management and performance management software, helping organisations simplify compliance, develop employee skills, and measure business impact through an integrated platform that combines LMS, performance reviews, and analytics.
image: https://www.kallidus.com/wp-content/uploads/2022/07/Development-Solutions-Image.png
layout: provider
modified: '2026-10-26'
name: Kallidus
nav: Providers
network: true
overview: 'Kallidus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LMS, Performance Management, Compliance, and Employee Development.


  Kallidus'' developer surface includes support, engineering blog, documentation, pricing, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 18.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kallidus/kallidus-2026-11-03T134302.png
security:
- kind: domain-security
  name: Kallidus Domain Security
  slug: kallidus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kallidus
tags:
- Company
- LMS
- Performance Management
- Compliance
- Employee Development
website: https://www.kallidus.com/
---
