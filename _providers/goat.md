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
  href: https://artifacts.apis.io/goat/security/goat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goat/security/goat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goat-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.goat.com/security/responsible-disclosure
- group: company
  title: ''
  type: Website
  url: https://www.goat.com
created: '2026-07-17'
description: GOAT (operated by GOAT Group) is a global online marketplace for authentic sneakers, apparel, and accessories, launched in 2015 and headquartered in the Los Angeles area. The platform pairs a consumer buying-and-selling experience with in-house authentication that verifies new and used footwear and streetwear from thousands of brands, and GOAT Group also operates the Flight Club consignment stores and the alias seller platform. GOAT was surfaced as a portfolio company of a16z, accel, index-ventures, initialized-capital, matrix-partners, and sv-angel and added to the API Evangelist network as a venture-backed company profile. It runs a consumer commerce platform rather than a public developer API, so this enriched profile focuses on verified company identity and the security surface probed from its public domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goat.png
layout: provider
modified: '2026-07-19'
name: GOAT
nav: Providers
network: true
overview: GOAT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Marketplace, Retail, and Fashion.
random_paper: 27
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goat/goat-2026-10-11T185821.png
security:
- kind: domain-security
  name: GOAT Domain Security
  slug: goat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GOAT Vulnerability Disclosure
  slug: goat-vulnerability-disclosure
  summary_line: no policy recorded
slug: goat
tags:
- Company
- Commerce
- Marketplace
- Retail
- Fashion
- Sneakers
- Apparel
website: https://www.goat.com
---
