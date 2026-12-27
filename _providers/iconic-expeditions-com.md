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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://iconic-expeditions.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/iconic-expeditions-com/llms/iconic-expeditions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iconic-expeditions-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/iconic-expeditions-com/well-known/iconic-expeditions-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iconic-expeditions-com-security.txt
- group: agent
  href: https://artifacts.apis.io/iconic-expeditions-com/well-known/iconic-expeditions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iconic-expeditions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/iconic-expeditions-com/hosts/iconic-expeditions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iconic-expeditions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iconic-expeditions-com/vendors/iconic-expeditions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iconic-expeditions-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iconic-expeditions.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iconic-expeditions.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://iconic-expeditions.com/blog/
- group: auth
  href: https://artifacts.apis.io/iconic-expeditions-com/security/iconic-expeditions-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iconic-expeditions-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iconic-expeditions-com/security/iconic-expeditions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconic-expeditions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iconic-expeditions.com/
coverage:
  checked: '2026-11-12'
  detail: Iconic Expeditions provides luxury travel services and does not offer a public developer program or API.
  evidence:
  - status: 200
    url: https://iconic-expeditions.com/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Iconic Expeditions is a luxury safari specialist offering bespoke private safaris across Tanzania, Kenya, Uganda, Rwanda, Namibia, Botswana and Zimbabwe. The company’s team knows Africa’s camps and lodges first‑hand, delivering tailored high‑end travel experiences for discerning travelers. Their services include custom itinerary planning, accommodation selection, and on‑ground support, emphasizing sustainability and authentic cultural immersion.
image: https://iconic-expeditions.com/wp-content/uploads/2022/06/Africa-Botswana-Okavango-Delta-Tours1.webp
layout: provider
modified: '2026-11-12'
name: Iconic Expeditions
nav: Providers
network: true
overview: 'Iconic Expeditions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Safari, Luxury, Africa, and Bespoke.


  Iconic Expeditions'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iconic-expeditions-com/iconic-expeditions-com-2026-12-08T215816.png
security:
- kind: domain-security
  name: Iconic Expeditions Domain Security
  slug: iconic-expeditions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Iconic Expeditions Vulnerability Disclosure
  slug: iconic-expeditions-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iconic-expeditions-com
tags:
- Travel
- Safari
- Luxury
- Africa
- Bespoke
website: https://iconic-expeditions.com/
---
