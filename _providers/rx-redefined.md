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
  href: https://artifacts.apis.io/rx-redefined/plans/rx-redefined-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rx-redefined-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rx-redefined/rate-limits/rx-redefined-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rx-redefined-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/rx-redefined/security/rx-redefined-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rx-redefined-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rxredefined.com/
- group: company
  title: ''
  type: About
  url: https://rxredefined.com/company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rxredefined.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.rxredefined.com/login
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@press_48315
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rxredefined/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/rxredefined
- group: company
  title: ''
  type: Careers
  url: https://ats.rippling.com/rxredefined/jobs
- group: operate
  title: ''
  type: Support
  url: mailto:support@rxredefined.com
- group: agent
  href: https://artifacts.apis.io/rx-redefined/llms/rx-redefined-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rx-redefined-llms.txt
- group: design
  href: https://artifacts.apis.io/rx-redefined/conformance/rx-redefined-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rx-redefined-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rx-redefined/conformance/rx-redefined-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rx-redefined-conformance.yml
- group: other
  href: https://artifacts.apis.io/rx-redefined/privacy/rx-redefined-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rx-redefined-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: 'Rx Redefined ships a DMEPOS platform only as a customer-only web application — app.rxredefined.com 307s every path to /login and its robots.txt is `Disallow: /` — while the four-page marketing site has no developer, docs or API section and returns a real 404 for /openapi.json, /llms.txt and every /.well-known path, and no api./docs./developer. subdomain resolves.'
  evidence:
  - status: 404
    url: https://rxredefined.com/openapi.json
  - status: 404
    url: https://rxredefined.com/llms.txt
  - status: 404
    url: https://rxredefined.com/.well-known/api-catalog
  - status: 200
    url: https://app.rxredefined.com/robots.txt
  - status: 404
    url: https://api.github.com/orgs/rxredefined
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Rx Redefined Inc is a healthcare technology company in Arroyo Grande, California, founded in 2018, that operates a patented, compliance-focused DMEPOS (durable medical equipment, prosthetics, orthotics and supplies) platform for physicians. The platform lets a medical practice become a licensed physician-owned DMEPOS supplier and distribute medical supplies — insulin pumps, breast pumps, ostomy pouches, urinary catheters — directly to its own patients instead of handing the order to a third-party supplier. It ships two products: a Full-Service product built around physician personal performance, and an In-Office product built around the in-office ancillary services exception. The platform covers CMS licensing onboarding, electronic ordering with per-order compliance and eligibility checks, supply-chain integration with 10+ U.S. distribution centers, and end-to-end revenue-cycle and audit management. The company reports use across 350+ U.S. clinics and runs on ISO 27001 certified
  infrastructure with HIPAA controls. The product is a customer-only web application at app.rxredefined.com; Rx Redefined publishes no public API, developer portal, SDK or machine-readable contract of any kind.'
image: https://rxredefined.com/apple-touch-icon.png
layout: provider
modified: '2026-08-26'
name: Rx Redefined
nav: Providers
network: true
overview: 'Rx Redefined is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Supplies, DMEPOS, and DME.


  Rx Redefined''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Rx Redefined Plans Pricing
  plan_count: 0
  slug: rx-redefined-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Rx Redefined Rate Limits
  slug: rx-redefined-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rx-redefined/rx-redefined-2026-09-02T154222.png
security:
- kind: domain-security
  name: Rx Redefined Domain Security
  slug: rx-redefined-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rx-redefined
tags:
- Company
- Healthcare
- Medical Supplies
- DMEPOS
- DME
- Compliance
- HIPAA
- Revenue Cycle Management
- Supply Chain
- Physicians
- Clinical
website: https://rxredefined.com/
---
