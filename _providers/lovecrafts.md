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
    agentic_commerce: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.lovecrafts.com/
- group: auth
  href: https://artifacts.apis.io/lovecrafts/well-known/lovecrafts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lovecrafts-security.txt
- group: agent
  href: https://artifacts.apis.io/lovecrafts/well-known/lovecrafts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lovecrafts-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lovecrafts/security/lovecrafts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovecrafts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lovecrafts/security/lovecrafts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lovecrafts-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lovecrafts.com/security.html
created: '2026-07-17'
description: LoveCrafts (LoveCrafts Group Limited) is a UK-based crafting commerce and community platform — "your home to shop, share and dream in crafts" — selling yarns and fibers, knitting, crochet, sewing, quilting and embroidery patterns, supplies, tools, kits and fabrics, alongside free and paid patterns, tutorials and inspiration content. It operates localized storefronts for North America, the UK, Germany, Australia and France on a Nuxt-based e-commerce stack. LoveCrafts was surfaced as a portfolio company of Balderton Capital and added to the API Evangelist network. It exposes no public developer portal or API surface; the only machine-discoverable public artifact is an RFC 9116 security.txt with a responsible- disclosure policy (no bug bounty programme).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lovecrafts.png
layout: provider
modified: '2026-07-20'
name: lovecrafts
nav: Providers
network: true
overview: lovecrafts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crafts, E-Commerce, Retail, and Marketplace.
random_paper: 1
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovecrafts/lovecrafts-2026-10-11T110605.png
security:
- kind: domain-security
  name: lovecrafts Domain Security
  slug: lovecrafts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: lovecrafts Vulnerability Disclosure
  slug: lovecrafts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lovecrafts
tags:
- Company
- Crafts
- E-Commerce
- Retail
- Marketplace
- Community
- Patterns
- Consumer
website: https://www.lovecrafts.com/
---
