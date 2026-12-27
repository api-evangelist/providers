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
- group: auth
  href: https://artifacts.apis.io/monisnap/security/monisnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monisnap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monisnap.com/fr/
- group: design
  href: https://artifacts.apis.io/monisnap/conformance/monisnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monisnap-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/monisnap/plans/monisnap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monisnap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monisnap/rate-limits/monisnap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monisnap-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/monisnap/llms/monisnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monisnap-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://monisnap.zendesk.com/hc/fr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.monisnap.com/monisnap/legal/monisnap-legal-notice.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monisnap.com/fr/politique-de-confidentialite/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Monisnap
- group: company
  title: ''
  type: Blog
  url: https://dev.to/monisnap
- group: company
  title: ''
  type: BlogRSS
  url: https://dev.to/feed/monisnap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monisnap
- group: commercial
  href: https://artifacts.apis.io/monisnap/terms/monisnap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monisnap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monisnap/privacy/monisnap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monisnap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monisnap/eligibility/monisnap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monisnap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monisnap/ai-preferences/monisnap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monisnap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monisnap/data-license/monisnap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monisnap-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: 'MONI markets a B2B "Moni-as-a-Service" remittance-as-a-service platform that Nickel and Bnext already embed, but ships it entirely through direct sales — there is no developer portal to gate: api., docs., developer., developers. and sandbox.monisnap.com all NXDOMAIN, and every /.well-known/ discovery path on the two live hosts 404s.'
  evidence:
  - status: 0
    url: https://developer.monisnap.com/
  - status: 404
    url: https://www.monisnap.com/.well-known/api-catalog
  - status: 404
    url: https://allo.monisnap.com/.well-known/agent-card.json
  - status: 404
    url: https://www.monisnap.com/llms.txt
  - status: 403
    url: https://www.monisnap.com/gb/
  reason: sales-gate
  state: gated
created: '2026-08-17'
description: 'MONI, formerly Monisnap, is a Paris-based remittance fintech founded in 2017 by Raphaël Rivière, Jean-Baptiste Bouvier and Jonathan Brossard. It lets diaspora customers in France, Spain and the United Kingdom send money to roughly 150 countries — as cash pickup across a partner network of some 350,000 payout points, as a transfer into a mobile money wallet, as mobile airtime top-up with more than 800 operators, or as a prepaid card recharge — through a consumer app and the monisnap.com and allo.monisnap.com storefronts. Alongside the consumer product MONI runs a B2B "Moni-as-a-Service" remittance-as-a-service platform that banks and neobanks such as Nickel and Bnext embed white-label in their own applications. MONISNAP SAS is registered with the French ACPR as a payment services agent of MPS SAS, an authorised payment institution (CIB 17738). MONI publishes no public API: there is no developer portal, no API reference and no machine-readable contract on any MONI host — the
  partner platform is reached through a sales conversation.'
image: https://www.monisnap.com/logo.png
layout: provider
modified: '2026-08-17'
name: MONI (Ex-Monisnap)
nav: Providers
network: true
overview: 'MONI (Ex-Monisnap) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech Insurtech, Money Transfer, Remittances, and Payments.


  MONI (Ex-Monisnap)''s developer surface includes support, engineering blog, and 16 more developer resources.'
plans:
- name: MONI (Ex-Monisnap) Plans Pricing
  plan_count: 0
  slug: monisnap-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: MONI (Ex-Monisnap) Rate Limits
  slug: monisnap-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 19.5
      score: 15.1
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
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
  previous_composite: 15.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monisnap/monisnap-2026-09-02T150630.png
security:
- kind: domain-security
  name: MONI (Ex-Monisnap) Domain Security
  slug: monisnap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: monisnap
tags:
- Company
- Fintech Insurtech
- Money Transfer
- Remittances
- Payments
- Mobile Money
- Airtime Top-Up
- Prepaid Cards
- Embedded Finance
- France
website: https://www.monisnap.com/fr/
---
