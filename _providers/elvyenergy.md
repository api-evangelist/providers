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
api_count: 1
apis:
- description: Public API documentation is not publicly machine‑readable; the site provides developer information but no OpenAPI/GraphQL spec.
  name: Elvyenergy API
  slug: elvyenergy-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/elvyenergy/security/elvyenergy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/elvyenergy-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/elvyenergy/llms/elvyenergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elvyenergy-llms.txt
- group: auth
  href: https://artifacts.apis.io/elvyenergy/well-known/elvyenergy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elvyenergy-security.txt
- group: auth
  href: https://artifacts.apis.io/elvyenergy/well-known/elvyenergy-elvyenergy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elvyenergy-elvyenergy-security.txt
- group: agent
  href: https://artifacts.apis.io/elvyenergy/well-known/elvyenergy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elvyenergy-well-known.yml
- group: other
  href: https://artifacts.apis.io/elvyenergy/hosts/elvyenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elvyenergy-hosts.yml
- group: other
  href: https://artifacts.apis.io/elvyenergy/vendors/elvyenergy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elvyenergy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elvyenergy.com/sv-se/anvandarvillkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elvyenergy.com/sv-se/integritetspolicy
- group: auth
  href: https://artifacts.apis.io/elvyenergy/security/elvyenergy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elvyenergy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elvyenergy/security/elvyenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elvyenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elvyenergy.com
- group: operate
  title: ''
  type: Support
  url: https://www.elvyenergy.com/sv-se/kundtjanst
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elvyenergy.com/sv-se/offert
- group: company
  title: ''
  type: Blog
  url: https://www.elvyenergy.com/sv-se/press
coverage:
  checked: '2026-12-13'
  detail: Developer pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract is published.
  evidence:
  - status: 200
    url: https://www.elvyenergy.com/sv-se
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Elvyenergy provides subscription-based electricity and heating solutions for households in Sweden, offering fixed-price energy contracts for up to 15 years. Their platform combines renewable energy sources, heat pumps, solar panels, and battery storage, allowing customers to manage consumption via an app. The service emphasizes transparent pricing, no hidden fees, and installation of equipment without upfront costs, aiming to simplify home energy management and reduce reliance on variable market rates.
image: https://2climnakkyazpe7h.public.blob.vercel-storage.com/media/elvy-nojd-solcellskund-villa-HZYJn8gp8g9lmrvfmhcfxqSYyk1klZ.jpg
layout: provider
modified: '2026-12-13'
name: Elvyenergy
nav: Providers
network: true
overview: 'Elvyenergy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Subscription, Renewables, Sweden, and Home Heating.


  Elvyenergy''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 13.2
      score: 18.0
      weight: 0.15
    base: 15.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elvyenergy Domain Security
  slug: elvyenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elvyenergy Vulnerability Disclosure
  slug: elvyenergy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: elvyenergy
tags:
- Energy
- Subscription
- Renewables
- Sweden
- Home Heating
website: https://elvyenergy.com
---
