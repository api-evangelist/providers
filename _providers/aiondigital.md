---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/aiondigital/security/aiondigital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiondigital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiondigital.com/
- group: company
  title: ''
  type: About
  url: https://aiondigital.com/about-us/
- group: operate
  title: ''
  type: Support
  url: https://aiondigital.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://aiondigital.com/resources/?tab=blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://aiondigital.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiondigital.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aiondigital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aiondigital
- group: build
  href: https://artifacts.apis.io/aiondigital/packages/aiondigital-packages.yml
  title: ''
  type: Packages
  url: packages/aiondigital-packages.yml
- group: agent
  href: https://artifacts.apis.io/aiondigital/llms/aiondigital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiondigital-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aiondigital/plans/aiondigital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiondigital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aiondigital/rate-limits/aiondigital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiondigital-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aiondigital/conformance/aiondigital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiondigital-conformance.yml
- group: other
  href: https://artifacts.apis.io/aiondigital/privacy/aiondigital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiondigital-privacy-policy.yml
coverage:
  checked: '2026-09-14'
  detail: 'Aion Digital markets an API gateway, "API management with API analytics" and — via a 2019 Open Bank Project partnership — a 200+ API catalogue with a sandbox, but publishes no developer route to any of it: every call to action on aiondigital.com and ekyc.aiondigital.com is "Request a demo", and api., apis., developer., developers., docs., portal., sandbox., openbanking., rubix. and app. under aiondigital.com are all NXDOMAIN.'
  evidence:
  - status: 200
    url: https://aiondigital.com/aion-rubix/
  - status: 404
    url: https://aiondigital.com/openapi.json
  - status: 404
    url: https://aiondigital.com/.well-known/api-catalog
  - status: 404
    url: https://aiondigital.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-09-14'
description: 'Aion Digital is a Bahrain-headquartered digital banking platform vendor, operated by Waqfe W.L.L and founded in 2017, that sells bank-in-a-box software to financial institutions across the GCC and Pakistan. Its product lines are eKYC and digital onboarding, retail digital banking, corporate digital banking, an AI layer (Aion Hikmah) and the Aion Rubix platform, whose marketed components include an API gateway, an API management and analytics platform, and modular middleware with pre-integrations. Aion Digital markets an API platform and, through a 2019 Open Bank Project partnership, an API catalogue and sandbox delivered to its bank customers, but it publishes no public developer portal, API reference, or machine-readable contract of its own: every developer-facing call to action on aiondigital.com and ekyc.aiondigital.com is "Request a demo". The one public first-party code it does ship is a small set of internal platform libraries on npm and an iOS analytics framework on
  GitHub.'
image: https://aiondigital.com/wp-content/uploads/2022/07/cropped-Artboard-1-192x192.png
layout: provider
modified: '2026-09-14'
name: Aion Digital
nav: Providers
network: true
overview: 'Aion Digital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Digital Banking, and Fintech.


  Aion Digital''s developer surface includes support, engineering blog, and 13 more developer resources.'
plans:
- name: Aion Digital Plans Pricing
  plan_count: 0
  slug: aiondigital-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Aion Digital Rate Limits
  slug: aiondigital-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bahrain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 8.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiondigital/aiondigital-2026-10-11T093337.png
security:
- kind: domain-security
  name: Aion Digital Domain Security
  slug: aiondigital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiondigital
tags:
- Company
- Banking
- Financial Services
- Digital Banking
- Fintech
- Open Banking
- eKYC
- Identity Verification
- Onboarding
- Artificial Intelligence
- Bahrain
- Middle East
website: https://aiondigital.com/
---
