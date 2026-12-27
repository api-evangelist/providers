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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/accesshope/security/accesshope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accesshope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myaccesshope.org/
- group: company
  title: ''
  type: About
  url: https://www.myaccesshope.org/about
- group: company
  title: ''
  type: Blog
  url: https://www.myaccesshope.org/blog
- group: company
  title: ''
  type: News
  url: https://www.myaccesshope.org/news
- group: operate
  title: ''
  type: PressReleases
  url: https://www.myaccesshope.org/press-releases
- group: company
  title: ''
  type: Careers
  url: https://www.myaccesshope.org/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myaccesshope.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myaccesshope.org/terms
- group: start
  title: ''
  type: Login
  url: https://app.myaccesshope.org/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accesshope
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/myaccesshope
- group: design
  href: https://artifacts.apis.io/accesshope/conformance/accesshope-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accesshope-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.myaccesshope.org/press-releases/accesshope-wins-2024-fortress-cybersecurity-award
- group: auth
  href: https://artifacts.apis.io/accesshope/security/accesshope-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accesshope-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/accesshope/llms/accesshope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accesshope-llms.txt
- group: company
  title: ''
  type: BlogRSS
  url: https://www.myaccesshope.org/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/accesshope/terms/accesshope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accesshope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accesshope/privacy/accesshope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accesshope-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accesshope/compliance/accesshope-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accesshope-compliance.yml
- group: other
  href: https://artifacts.apis.io/accesshope/eligibility/accesshope-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accesshope-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/accesshope/data-license/accesshope-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accesshope-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: AccessHope onboards employer clients with a weekly eligibility file coordinated by an implementation team rather than an API; its only software surfaces are the credentialed member portal at app.myaccesshope.org (NextAuth credentials provider, robots.txt Disallow /) and a login-gated document portal at docs.myaccesshope.org, and there is no developer portal, API reference, spec, SDK or /.well-known/ document anywhere on the myaccesshope.org estate.
  evidence:
  - status: 404
    url: https://www.myaccesshope.org/developers
  - status: 404
    url: https://www.myaccesshope.org/api
  - status: 404
    url: https://www.myaccesshope.org/openapi.json
  - status: 404
    url: https://www.myaccesshope.org/.well-known/agent-card.json
  - status: 200
    url: https://app.myaccesshope.org/api/auth/providers
  - status: 200
    url: https://app.myaccesshope.org/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'AccessHope is a Los Angeles-area health benefits company, founded in 2019 and wholly owned by City of Hope, that delivers remote cancer expertise as an employer-sponsored benefit. Its subspecialist teams review a member''s pathology, imaging, molecular testing and treatment plan against the latest evidence from a coalition of National Cancer Institute-designated Comprehensive Cancer Centers — City of Hope, Dana-Farber Cancer Institute, Emory Winship, Fred Hutch, Johns Hopkins Kimmel, Northwestern Medicine Lurie, and UT Southwestern Simmons — and return guidance to the member''s own local oncologist rather than moving the patient. AccessHope reports roughly 9 million covered members across 700+ employer and health-plan clients, including 70+ Fortune 500 companies. Delivery is business-to-business: employers, benefits consultants, health plans and navigation partners onboard through an eligibility file feed and an implementation-managed workflow, while members and clinical staff
  use credentialed web portals. AccessHope publishes no public developer program, API documentation, or machine-readable API contract.'
image: https://www.myaccesshope.org/hubfs/Logo.svg
layout: provider
modified: '2026-08-06'
name: AccessHope
nav: Providers
network: true
overview: 'AccessHope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Cancer Care, and Employee Benefits.


  AccessHope''s developer surface includes engineering blog, product news, and 20 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 17.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accesshope/accesshope-2026-08-07T160757.png
security:
- kind: domain-security
  name: AccessHope Domain Security
  slug: accesshope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AccessHope Trust Center
  slug: accesshope-trust-center
  summary_line: HITRUST CSF r2, SOC 2 Type I, SOC 2 Type II
slug: accesshope
tags:
- Company
- Healthcare
- Oncology
- Cancer Care
- Employee Benefits
- Health Benefits
- Digital Health
- Telehealth
- Second Opinion
- Employer Health
website: https://www.myaccesshope.org/
---
