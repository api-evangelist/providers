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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snapcare/plans/snapcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/snapcare/rate-limits/snapcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snapcare-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://snapcare.com/
- group: company
  title: ''
  type: Blog
  url: https://snapcare.com/articles
- group: operate
  title: ''
  type: Support
  url: https://snapcare.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapcare.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapcare.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.snapcare.com/
- group: agent
  href: https://artifacts.apis.io/snapcare/llms/snapcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapcare-llms.txt
- group: auth
  href: https://artifacts.apis.io/snapcare/security/snapcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapcare-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/snapcare/terms/snapcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snapcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snapcare/privacy/snapcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snapcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snapcare/eligibility/snapcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snapcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snapcare/ai-preferences/snapcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snapcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snapcare/data-license/snapcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snapcare-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: SnapCare sells Booker as a managed SaaS to healthcare organizations and publishes nothing for developers — no /developers or /api route, api.snapcare.com and docs.snapcare.com are NXDOMAIN, the GitHub org `snapcare` has zero public repositories, and app.snapcare.com (the Booker SPA) returns clean JSON 404s on every /.well-known path rather than any discovery document; a Fastly JavaScript bot challenge on the marketing origin additionally blocked reading the llms.txt SnapCare does serve.
  evidence:
  - status: 0
    url: https://api.snapcare.com/openapi.json
  - status: 404
    url: https://snapcare.com/.well-known/api-catalog
  - status: 404
    url: https://app.snapcare.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/snapcare/repos
  - status: 200
    url: https://snapcare.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: SnapCare is an Atlanta-based healthcare workforce company, founded in 2017 as SnapNurse and relaunched under the SnapCare name in 2023, that pairs a national clinician marketplace with Booker, its SaaS workforce platform for hospitals, post-acute facilities, agency suppliers and clinicians. Booker combines predictive scheduling against census and historical demand trends, real-time per-diem shift fulfillment, internal float-pool management, same-day pay, and escalation of unfilled shifts to approved contingent suppliers. SnapCare acquired predictive staffing analytics vendor Medecipher in 2024 and merged with the nurse community connectRN in April 2026, raising a Series A led by Suvretta Capital. SnapCare sells the platform to healthcare organizations rather than to developers; no public developer program, API reference, or machine-readable API contract was found on its public surface.
layout: provider
modified: '2026-08-28'
name: SnapCare
nav: Providers
network: true
overview: 'SnapCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Staffing, Workforce Management, and Scheduling.


  SnapCare''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: SnapCare Plans Pricing
  plan_count: 0
  slug: snapcare-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: SnapCare Rate Limits
  slug: snapcare-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snapcare/snapcare-2026-09-02T155956.png
security:
- kind: domain-security
  name: SnapCare Domain Security
  slug: snapcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snapcare
tags:
- Company
- Healthcare
- Staffing
- Workforce Management
- Scheduling
- Marketplace
- Human Resources
- Nursing
website: https://snapcare.com/
---
