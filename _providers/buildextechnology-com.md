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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/buildextechnology-com/llms/buildextechnology-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buildextechnology-com-llms.txt
- group: other
  href: https://artifacts.apis.io/buildextechnology-com/hosts/buildextechnology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildextechnology-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/buildextechnology-com/vendors/buildextechnology-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildextechnology-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildextechnology.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://buildextechnology.com/blog/
- group: auth
  href: https://artifacts.apis.io/buildextechnology-com/security/buildextechnology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildextechnology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildextechnology.com/
- group: company
  title: ''
  type: About
  url: https://buildextechnology.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://buildextechnology.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildextechnology.com/terms/
- group: commercial
  href: https://artifacts.apis.io/buildextechnology-com/terms/buildextechnology-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buildextechnology-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buildextechnology-com/privacy/buildextechnology-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buildextechnology-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/buildextechnology-com/data-license/buildextechnology-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buildextechnology-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No public API documentation or machine‑readable contract was found on the company's website.
  evidence:
  - status: 200
    url: https://buildextechnology.com/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: BUILDEX Technology Co Ltd is an engineering‑led supplier of aluminium ceiling and façade systems and container‑based modular buildings. Based in China, it serves markets across the Middle East, North Africa, Southeast Asia and Europe, offering flat‑pack, expandable and detachable container houses, space capsules and modular office or shop structures, all custom‑drawn and inspected before shipment. The company emphasizes modular, lightweight construction solutions for workforce housing, site offices and commercial spaces.
image: https://buildextechnology.com/img/case-expandable-01.webp
layout: provider
modified: '2026-11-03'
name: BUILDEX
nav: Providers
network: true
overview: 'BUILDEX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Modular Buildings, Aluminium Ceilings, Container Houses, Prefabricated, and China.


  BUILDEX''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BUILDEX Domain Security
  slug: buildextechnology-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buildextechnology-com
tags:
- Modular Buildings
- Aluminium Ceilings
- Container Houses
- Prefabricated
- China
website: https://buildextechnology.com/
---
