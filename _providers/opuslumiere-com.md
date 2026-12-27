---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opuslumiere-com/plans/opuslumiere-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opuslumiere-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/opuslumiere-com/security/opuslumiere-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opuslumiere-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/opuslumiere-com/llms/opuslumiere-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opuslumiere-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/opuslumiere-com/well-known/opuslumiere-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opuslumiere-com-security.txt
- group: agent
  href: https://artifacts.apis.io/opuslumiere-com/well-known/opuslumiere-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opuslumiere-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opuslumiere-com/hosts/opuslumiere-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opuslumiere-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opuslumiere-com/vendors/opuslumiere-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opuslumiere-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opuslumiere-com/security/opuslumiere-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opuslumiere-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opuslumiere-com/security/opuslumiere-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opuslumiere-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opuslumiere.com/
- group: company
  title: ''
  type: About
  url: https://opuslumiere.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://opuslumiere.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://opuslumiere.com/photographer-london-prices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opuslumiere.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opuslumiere.com/terms/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://opuslumiere.com/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Opus Lumière is a boutique fine‑art photography studio based in London, offering maternity, newborn, family, couples and model portrait sessions. Founded by Joy and Annie, they combine photographic expertise with artistic direction, providing studio, outdoor and at‑home shoots. Their services include a 3D virtual gallery, personalized consultations, and a focus on timeless, high‑quality images that last decades. Over ten years of experience serve families across London, emphasizing a relaxed, creative process.
image: https://i0.wp.com/opuslumiere.com/wp-content/uploads/2026/08/london-fashion-photographer-17-og.jpg
layout: provider
modified: '2026-11-20'
name: Opus Lumière
nav: Providers
network: true
overview: 'Opus Lumière is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Fine Art, London, Boutique, and Family.


  Opus Lumière''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Opus Lumière Plans Pricing
  plan_count: 11
  slug: opuslumiere-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opus Lumière Domain Security
  slug: opuslumiere-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Opus Lumière Vulnerability Disclosure
  slug: opuslumiere-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opuslumiere-com
tags:
- Photography
- Fine Art
- London
- Boutique
- Family
website: https://opuslumiere.com/
---
