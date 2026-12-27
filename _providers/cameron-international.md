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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cameron-international/security/cameron-international-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cameron-international-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cameron-international/security/cameron-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cameron-international-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cameron
- group: company
  title: ''
  type: Website
  url: https://www.slb.com/legacy-companies/cameron-products
- group: other
  title: ''
  type: ParentCompany
  url: https://www.slb.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.delfi.slb.com/
- group: other
  title: ''
  type: DELFI
  url: https://www.software.slb.com/delfi/what-is-delfi
- group: company
  title: ''
  type: News
  url: https://www.slb.com/news
- group: build
  title: ''
  type: Integrations
  url: https://www.slb.com/partners
- group: agent
  href: https://artifacts.apis.io/cameron-international/well-known/cameron-international-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cameron-international-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cameron-international/well-known/cameron-international-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cameron-international-security.txt
- group: auth
  href: https://artifacts.apis.io/cameron-international/security/cameron-international-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cameron-international-vulnerability-disclosure.yml
coverage:
  checked: '2026-09-05'
  detail: Cameron International no longer exists as an operating company — its own domain www.c-a-m.com and the cameron.slb.com subdomain both 301 to SLB's /legacy-companies/cameron-products page, and STEP 0b contract discovery (openapi/swagger/api-docs, GraphQL, MCP tools/list, agent-card and OGC probes) returned clean 404s on every Cameron and SLB host including the DELFI developer portal, which serves only an Angular single-page shell.
  evidence:
  - status: 301
    url: https://www.c-a-m.com/
  - status: 301
    url: https://cameron.slb.com/
  - status: 404
    url: https://www.slb.com/products-and-services/delivering-domain-expertise/surface/cameron-surface
  - status: 404
    url: https://developer.delfi.slb.com/openapi.json
  - status: 404
    url: https://www.slb.com/.well-known/api-catalog
  - status: 200
    url: https://www.slb.com/.well-known/security.txt
  reason: defunct
  state: none
created: '2026-03-23'
description: Cameron International (formerly Cooper Cameron Corporation) was a leading provider of flow equipment products, systems, and services to the worldwide oil, gas, and process industries. In 2016 the business was acquired by Schlumberger (now SLB) and its pressure-control, drilling, subsea, valves, measurement, and compression product lines were integrated into SLB's digital oilfield portfolio. Cameron-branded capabilities are now delivered and integrated through the SLB DELFI digital platform and its developer APIs rather than through a standalone Cameron developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cameron-international.png
layout: provider
modified: '2026-09-05'
name: Cameron International
nav: Providers
network: true
overview: 'Cameron International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oil and Gas, Energy, Flow Equipment, Schlumberger, and Industrial.


  Cameron International''s developer surface includes product news and 11 more developer resources.'
press:
- date: ''
  title: 'Forbes Earnings Preview: Cameron International'
  url: https://www.forbes.com/sites/narrativescience/2014/01/28/forbes-earnings-preview-cameron-international-6/
- date: ''
  title: Schlumberger to buy oilfield gear maker Cameron in $14.8 ...
  url: https://www.reuters.com/article/business/schlumberger-to-buy-oilfield-gear-maker-cameron-in-148-billion-deal-idUSKCN0QV11T/
- date: ''
  title: Schlumberger Completes Merger with Cameron
  url: https://www.slb.com/newsroom/press-release/2016/pr-2016-0401-cameron-merger-complete
- date: ''
  title: 'Not Your Granddaddy''s OFS Provider: Schlumberger and ...'
  url: https://www.oilandgas360.com/not-your-granddaddys-ofs-provider-schlumberger-and-cameron-are-primed-to-change-how-its-done-at-the-wellhead/
- date: ''
  title: Cameron International 2026 Company Profile
  url: https://pitchbook.com/profiles/company/41282-47
random_paper: 26
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 13.2
      score: 13.1
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cameron-international/cameron-international-2026-06-20T173912.png
security:
- kind: domain-security
  name: Cameron International Domain Security
  slug: cameron-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cameron International Vulnerability Disclosure
  slug: cameron-international-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cameron-international
tags:
- Oil and Gas
- Energy
- Flow Equipment
- Schlumberger
- Industrial
- Fortune 500
website: https://www.slb.com/legacy-companies/cameron-products
---
