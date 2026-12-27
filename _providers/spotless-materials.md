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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/spotless-materials/llms/spotless-materials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotless-materials-llms.txt
- group: agent
  href: https://artifacts.apis.io/spotless-materials/well-known/spotless-materials-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spotless-materials-well-known.yml
- group: other
  href: https://artifacts.apis.io/spotless-materials/hosts/spotless-materials-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spotless-materials-hosts.yml
- group: other
  href: https://artifacts.apis.io/spotless-materials/vendors/spotless-materials-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spotless-materials-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spotless-materials/security/spotless-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotless-materials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.industry.spotlessmaterials.com
- group: company
  title: ''
  type: About
  url: https://www.industry.spotlessmaterials.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.industry.spotlessmaterials.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.industry.spotlessmaterials.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spotless-materials/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/spotlesscoating
coverage:
  checked: '2026-12-23'
  detail: spotLESS Materials is a coatings manufacturer whose industry site (Squarespace) links no API or developer docs, and the only endpoints seen, /api/graphql and /api/mcp on spotlessmaterials.com, are Shopify's platform Storefront endpoints on its online store (behind a Cloudflare challenge), not a contract the company publishes.
  evidence:
  - status: 200
    url: https://www.industry.spotlessmaterials.com/
  - status: 403
    url: https://spotlessmaterials.com/api/graphql
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: spotLESS Materials Inc. is a Y Combinator-backed advanced materials coatings company in State College, Pennsylvania, founded in May 2018. It develops and sells environmentally sustainable non-stick, anti-fouling coatings based on a bio-inspired, self-healing liquid-entrenched smooth surface (LESS) technology that repels liquids, sludge, mineral deposits and ice. Its coatings serve medical, sanitation (through its sanipel brand), automotive glass, sensor and camera applications, among others. The company does not publish a public API, developer portal or API documentation.
image: https://static1.squarespace.com/static/61e5a327bc6b696739a0a407/t/61e62d1bb6816b5b61a20827/1642474779900/logo_blue.jpg?format=1500w
layout: provider
modified: '2026-12-23'
name: spotLESS Materials
nav: Providers
network: true
overview: 'spotLESS Materials is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Materials, Coatings, Anti-Fouling, and Sustainability.


  spotLESS Materials'' developer surface includes support and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: spotLESS Materials Domain Security
  slug: spotless-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotless-materials
tags:
- Company
- Advanced Materials
- Coatings
- Anti-Fouling
- Sustainability
- Manufacturing
- Y Combinator
website: https://www.industry.spotlessmaterials.com
---
