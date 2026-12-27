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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/makestar/hosts/makestar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makestar-hosts.yml
- group: other
  href: https://artifacts.apis.io/makestar/vendors/makestar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makestar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makestar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makestar.com/privacy
- group: auth
  href: https://artifacts.apis.io/makestar/security/makestar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makestar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makestar.com
coverage:
  checked: '2026-12-15'
  detail: The Makestar website provides no developer portal or API documentation, and no machine‑readable contracts were found.
  evidence:
  - status: 200
    url: https://www.makestar.com
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Makestar Inc. is a South Korean platform that connects creators with fans through crowdfunding, pre‑order sales, and fan‑engagement events. The site offers product launches, special benefit giveaways, and partnership opportunities, operating under business registration 120-88-24134 in Seoul. It provides integrated membership terms, privacy policies, and customer service in Korean business hours, and maintains active social media channels on Twitter, YouTube, Instagram, and Facebook.
image: https://www.makestar.com/og/og_makestar.jpeg
layout: provider
modified: '2026-12-15'
name: Makestar
nav: Providers
network: true
overview: Makestar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crowdfunding, E-Commerce, Fan Engagement, South Korea, and Platform.
random_paper: 16
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Makestar Domain Security
  slug: makestar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: makestar
tags:
- Crowdfunding
- E-Commerce
- Fan Engagement
- South Korea
- Platform
website: https://www.makestar.com
---
