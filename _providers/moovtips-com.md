---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Moovtips does not publish a public machine‑readable API specification.
  name: Moovtips API
  slug: moovtips-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/moovtips-com/plans/moovtips-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moovtips-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moovtips-com/conformance/moovtips-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moovtips-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/moovtips-com/llms/moovtips-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moovtips-com-llms.txt
- group: other
  href: https://artifacts.apis.io/moovtips-com/hosts/moovtips-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moovtips-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/moovtips-com/vendors/moovtips-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moovtips-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://moovtips.com/en/services/business-network-it-setup
- group: auth
  href: https://artifacts.apis.io/moovtips-com/security/moovtips-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moovtips-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moovtips.com/
- group: docs
  title: ''
  type: Documentation
  url: https://moovtips.com/fr/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://moovtips.com/fr/tarifs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moovtips.com/fr/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moovtips.com/fr/confidentialite
- group: commercial
  title: ''
  type: Legal
  url: https://moovtips.com/fr/mentions-legales
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec found on api.moovtips.com or moovtips.com.
  evidence:
  - status: 0
    url: https://api.moovtips.com/openapi.json
  - status: 404
    url: https://moovtips.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Moovtips is a digital agency based in Wyoming, USA, offering custom web, 3D, SEO, AI, and advertising services for small businesses, artisans, and TPEs in France. They build hand‑crafted websites, AI‑driven phone agents, and e‑commerce solutions, with transparent pricing and a focus on client acquisition.
image: https://moovtips.com/fr/opengraph-image?55f6c51488ec6189
layout: provider
modified: '2026-11-19'
name: Moovtips
nav: Providers
network: true
overview: 'Moovtips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Agency, Web Development, AI Services, SEO, and E-Commerce.


  Moovtips'' developer surface includes getting-started guide, documentation, pricing, legal docs, and 9 more developer resources.'
plans:
- name: Moovtips Plans Pricing
  plan_count: 37
  slug: moovtips-com-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moovtips Domain Security
  slug: moovtips-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moovtips-com
tags:
- Digital Agency
- Web Development
- AI Services
- SEO
- E-Commerce
- Small Business
website: https://moovtips.com/
---
