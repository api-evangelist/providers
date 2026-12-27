---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gccdomestic-com/well-known/gccdomestic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gccdomestic-com-security.txt
- group: commercial
  href: https://artifacts.apis.io/gccdomestic-com/plans/gccdomestic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gccdomestic-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gccdomestic-com/llms/gccdomestic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gccdomestic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gccdomestic-com/a2a/gccdomestic-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gccdomestic-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gccdomestic-com/well-known/gccdomestic-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gccdomestic-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/gccdomestic-com/well-known/gccdomestic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gccdomestic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gccdomestic-com/hosts/gccdomestic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gccdomestic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gccdomestic-com/vendors/gccdomestic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gccdomestic-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gccdomestic.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.gccdomestic.com/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gccdomestic.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gccdomestic.com/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gccdomestic.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.gccdomestic.com/login/
- group: company
  title: ''
  type: Blog
  url: https://www.gccdomestic.com/en/blog/
- group: auth
  href: https://artifacts.apis.io/gccdomestic-com/security/gccdomestic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gccdomestic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gccdomestic.com/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI or other machine-readable contract was found at https://api.gccdomestic.com/openapi.json (404).
  evidence:
  - status: 404
    url: https://api.gccdomestic.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: GCC Domestic operates a free, AI‑powered directory that lists and connects families with government‑verified domestic‑worker agencies across the six GCC countries. The platform verifies each agency on the official labour regulator portal of its country and enables families to search, view profiles and contact agencies via WhatsApp. It does not recruit workers itself and charges no fees to families or workers.
image: https://www.gccdomestic.com/og-image.jpg
layout: provider
modified: '2026-11-09'
name: GCC Domestic
nav: Providers
network: true
overview: 'GCC Domestic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Domestic Worker Directory, GCC, Agency Verification, AI Matching, and Household Services.


  GCC Domestic''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: GCC Domestic Plans Pricing
  plan_count: 3
  slug: gccdomestic-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 22.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gccdomestic-com/gccdomestic-com-2026-12-08T211452.png
security:
- kind: domain-security
  name: GCC Domestic Domain Security
  slug: gccdomestic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gccdomestic-com
tags:
- Domestic Worker Directory
- GCC
- Agency Verification
- AI Matching
- Household Services
website: https://gccdomestic.com/
---
