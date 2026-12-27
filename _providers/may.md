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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/may/plans/may-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/may-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/may/rate-limits/may-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/may-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/may/security/may-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/may-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.may.app/
- group: company
  title: ''
  type: About
  url: https://www.may.app/mission-may/
- group: company
  title: ''
  type: Blog
  url: https://www.may.app/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.may.app/feed/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/may-fdff94332145/fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.may.app/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.may.app/politique-de-confidentialite/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/may-sante/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/MaySanteParentalite/
- group: agent
  href: https://artifacts.apis.io/may/llms/may-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/may-llms.txt
- group: design
  href: https://artifacts.apis.io/may/conformance/may-conformance.yml
  title: ''
  type: Conformance
  url: conformance/may-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/may/terms/may-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/may-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/may/privacy/may-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/may-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/may/eligibility/may-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/may-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/may/ai-preferences/may-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/may-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/may/data-license/may-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/may-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: May is a direct-to-consumer mobile health app for parents — the whole public surface is a 51-page WordPress marketing site in three locales plus a seven-collection Intercom help center whose only partner-facing section routes health professionals, press and partnerships to an email conversation, and the sole backend hostname in the company's public DNS (capig.may.app, found in certificate-transparency logs) is a dangling CNAME to a deleted AWS Kubernetes ingress load balancer in eu-west-3.
  evidence:
  - status: 404
    url: https://www.may.app/openapi.json
  - status: 404
    url: https://www.may.app/graphql
  - status: 404
    url: https://www.may.app/.well-known/agent-card.json
  - status: 404
    url: https://www.may.app/.well-known/agent.json
  - status: 404
    url: https://www.may.app/.well-known/security.txt
  - status: 404
    url: https://www.may.app/llms.txt
  - status: 200
    url: https://www.may.app/page-sitemap.xml
  - status: 200
    url: https://www.may.app/wp-json/
  - status: 301
    url: https://may-sante.com/
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: May is a French digital-health company, operated by LN CARE SAS, whose mobile app supports future and new parents from fertility and pregnancy through the first years of a child's life. It pairs a medical messaging service staffed by French-qualified midwives, pediatric nurses and doctors — answering questions seven days a week from 8am to 10pm — with an expert-reviewed content library, roughly hour-long audio masterclasses, everyday tracking tools for sleep, feeding and weight, and Mya, an in-app AI medical assistant. Founded in Paris in 2020 by Cécilia Creuzet, Antoine Creuzet and Adrien Brunet, it reported more than 400,000 users and a team of around 80 health professionals, raised €7M in September 2024 to expand into Spain and the United Kingdom, and also sells a parental-support benefit to employers. It was surfaced as a portfolio company of Serena and profiled in the API Evangelist network; it publishes a consumer marketing site, a blog and an Intercom help center, but
  no public developer program, no API reference and no machine-readable API contract of any kind.
image: https://www.may.app/wp-content/uploads/2025/05/logo_may_sapin_fond_transparent.png
layout: provider
modified: '2026-08-17'
name: May
nav: Providers
network: true
overview: 'May is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Parenting, and Pregnancy.


  May''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: May Plans Pricing
  plan_count: 0
  slug: may-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: May Rate Limits
  slug: may-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 14.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/may/may-2026-09-02T150443.png
security:
- kind: domain-security
  name: May Domain Security
  slug: may-domain-security
  summary_line: TLSv1.3 · DMARC
slug: may
tags:
- Company
- Health
- Digital Health
- Parenting
- Pregnancy
- Maternal Health
- Consumer Health
- Mobile App
- Employee Benefits
- France
website: https://www.may.app/
---
