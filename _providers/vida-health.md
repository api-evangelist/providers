---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/vida-health/plans/vida-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vida-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vida-health/rate-limits/vida-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vida-health-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/vida-health/security/vida-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vida-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vida-health/llms/vida-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vida-health-llms.txt
- group: design
  href: https://artifacts.apis.io/vida-health/conventions/vida-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vida-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/vida-health/conformance/vida-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vida-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vida-health/conformance/vida-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vida-health-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.vida.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vida.com/resource-library/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vida.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://support.vida.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vidahealth
- group: start
  title: ''
  type: SignUp
  url: https://www.vida.com/clients/onboarding/step/account-creation
- group: start
  title: ''
  type: Login
  url: https://vida.com/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vida.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vida.com/privacy-policy/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.vida.com/contact-us/
- group: company
  title: ''
  type: NewsRoom
  url: https://www.vida.com/news-center/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/vida-health_stock/
- group: commercial
  href: https://artifacts.apis.io/vida-health/terms/vida-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vida-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vida-health/privacy/vida-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vida-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vida-health/eligibility/vida-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vida-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vida-health/ai-preferences/vida-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vida-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vida-health/data-license/vida-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vida-health-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: 'Vida''s production API host api.vida.com is live but returns a uniform HTTP 401 ({"error": "Invalid or expired access token"}) on every path — including /openapi.json, /graphql, /mcp and the whole /.well-known/ tree, so even the anonymous OAuth discovery documents RFC 8414 and RFC 9728 require are behind the token wall — and there is no developer host at all (developer.vida.com, developers.vida.com and docs.vida.com have no DNS record); the Partners page advertises "streamlined integrations with existing healthcare ecosystems" and "smooth and secure data sharing" but publishes no reference, spec or standard, routing every technical question to a get-a-demo form.'
  evidence:
  - status: 401
    url: https://api.vida.com/openapi.json
  - status: 401
    url: https://api.vida.com/.well-known/oauth-protected-resource
  - status: 401
    url: https://api.vida.com/graphql
  - status: 401
    url: https://api.vida.com/mcp
  - status: 404
    url: https://www.vida.com/.well-known/agent-card.json
  - status: 404
    url: https://www.vida.com/llms.txt
  - status: 404
    url: https://www.vida.com/pricing/
  - status: 200
    url: https://www.vida.com/partners/
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: 'Vida Health is a San Francisco-based virtual care company founded in 2014 that combines an AI-powered mobile app with a national network of licensed clinicians, coaches and therapists to prevent, manage and reverse chronic cardiometabolic and behavioral health conditions including obesity, diabetes, hypertension, depression and anxiety. Vida sells a turnkey enterprise programme to employers and health plans, layering GLP-1 prescribing and clinical oversight on top of behavioral coaching, and its platform ingests real-time readings from more than 100 connected devices and consumer health apps to feed outcome reporting back to its enterprise buyers. Vida publishes no public developer portal or API documentation: the API host api.vida.com is live but returns 401 on every path, and data/EHR integration for health plans and employers is arranged through enterprise sales rather than self-service onboarding.'
image: https://static.vida.com/wp-content/uploads/2025/03/20211650/Enterprise-3.png
layout: provider
modified: '2026-08-15'
name: Vida Health
nav: Providers
network: true
overview: 'Vida Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Virtual Care.


  Vida Health''s developer surface includes engineering blog, support, signup flow, and 21 more developer resources.'
plans:
- name: Vida Health Plans Pricing
  plan_count: 0
  slug: vida-health-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Vida Health Rate Limits
  slug: vida-health-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vida-health/vida-health-2026-09-02T165847.png
security:
- kind: domain-security
  name: Vida Health Domain Security
  slug: vida-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vida-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Virtual Care
- Chronic Care
- Behavioral Health
- Telehealth
- Employee Benefits
- Health Plans
website: https://www.vida.com/
---
