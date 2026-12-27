---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
- group: operate
  href: https://artifacts.apis.io/goodvest/rate-limits/goodvest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodvest-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/goodvest/security/goodvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodvest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodvest.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.goodvest.fr/blog
- group: operate
  title: ''
  type: Support
  url: https://community.goodvest.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Goodvest
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodvest.fr/tarifs
- group: commercial
  href: https://artifacts.apis.io/goodvest/plans/goodvest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodvest-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.goodvest.fr/pre-inscription
- group: start
  title: ''
  type: Login
  url: https://app.goodvest.fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodvest.fr/conditions-generales-dutilisation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodvest.fr/reglement-general-sur-la-protection-des-donnees
- group: design
  href: https://artifacts.apis.io/goodvest/conformance/goodvest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodvest-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.goodvest.fr/informations-durabilite
- group: agent
  href: https://artifacts.apis.io/goodvest/llms/goodvest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodvest-llms.txt
- group: commercial
  href: https://artifacts.apis.io/goodvest/terms/goodvest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodvest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodvest/privacy/goodvest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodvest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodvest/eligibility/goodvest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodvest-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/goodvest/data-license/goodvest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodvest-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Goodvest ships only end-user web and mobile clients; its private gunicorn backend at api.goodvest.fr returns 404 at the root and on every OpenAPI, GraphQL, MCP and /.well-known/ path probed, and the 802-URL public sitemap contains no developer, reference or API page at all.
  evidence:
  - status: 404
    url: https://api.goodvest.fr/openapi.json
  - status: 404
    url: https://api.goodvest.fr/graphql
  - status: 404
    url: https://api.goodvest.fr/.well-known/agent-card.json
  - status: 200
    url: https://www.goodvest.fr/sitemap.xml
  - status: 0
    url: https://developer.goodvest.fr/
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'Goodvest is a French mission-driven fintech (entreprise à mission) based in Paris that sells climate-aligned retail savings and investment products: an ISR assurance-vie (Goodvie, insured by Generali), a euro-fund assurance-vie (Goodlife, insured by Spirica), a Plan Épargne Retraite, a minors'' contract, a green Livret d''Épargne backed by CFCAL-Banque, and a Goodvest First private-management tier covering private equity, sustainable real estate, green infrastructure and structured products. Portfolios are screened against a published seven-filter methodology aligned with the Paris Agreement — fossil-fuel exclusion, carbon-footprint and biodiversity analysis — and every unit-linked support carries EU SFDR Article 8 or Article 9 sustainability disclosures. Goodvest SAS is registered with ORIAS (20007544) as an insurance broker and non-exclusive banking intermediary, is a member of ANACOFI-CIF, and is supervised by the ACPR and the AMF. It publishes a complete public fee schedule
  (0% entry, exit, arbitrage and performance fees) but no public API, SDK, webhook surface or developer portal of any kind.'
image: https://cdn.prod.website-files.com/6735d0b3c15a49054e06fe88/67c9766bfd3e213e868d8d80_Open%20graph.avif
layout: provider
modified: '2026-08-17'
name: Goodvest
nav: Providers
network: true
overview: 'Goodvest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate Tech, Fintech, Financial Services, and Investing.


  Goodvest''s developer surface includes engineering blog, support, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Goodvest Plans Pricing
  plan_count: 3
  slug: goodvest-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Goodvest Rate Limits
  slug: goodvest-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 25.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 26.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodvest/goodvest-2026-09-02T145624.png
security:
- kind: domain-security
  name: Goodvest Domain Security
  slug: goodvest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodvest
tags:
- Company
- Climate Tech
- Fintech
- Financial Services
- Investing
- Wealth Management
- Sustainable Finance
- ESG
- Insurance
- Retirement
- France
website: https://www.goodvest.fr/
---
