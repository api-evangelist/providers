---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A permanent festival of art and photography books, limited editions and prints, directly from independent publishers and self‑published artists worldwide.
  name: Artbook Society API
  slug: artbook-society-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/artbooksociety-com/llms/artbooksociety-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artbooksociety-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/artbooksociety-com/well-known/artbooksociety-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artbooksociety-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/artbooksociety-com/hosts/artbooksociety-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artbooksociety-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/artbooksociety-com/security/artbooksociety-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artbooksociety-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artbooksociety.com/
- group: company
  title: ''
  type: Blog
  url: https://www.artbooksociety.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.artbooksociety.com/en/legal/tariffs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.artbooksociety.com/en/legal/cguv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artbooksociety.com/en/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.artbooksociety.com/en/contact
- group: operate
  title: ''
  type: Roadmap
  url: https://www.artbooksociety.com/en/roadmap
coverage:
  checked: '2026-11-02'
  detail: The only API endpoint discovered is a POST-only /mcp, which cannot be accessed via GET, preventing contract retrieval.
  evidence:
  - status: 405
    url: https://www.artbooksociety.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Artbook Society is an international platform for art publishing, offering a permanent festival of art and photography books, limited editions and prints directly from independent publishers and self‑published artists worldwide. It connects artists, publishers, and collectors, fostering a global community of art enthusiasts.
image: https://cdn.artbooksociety.com/images/seo/og-default.jpg
layout: provider
modified: '2026-11-01'
name: Artbook Society
nav: Providers
network: true
overview: 'Artbook Society is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Publishing, Books, Photography, and Marketplace.


  Artbook Society''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 0
  name: Artbook Society Rate Limits
  slug: artbooksociety-com-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artbooksociety-com/artbooksociety-com-2026-12-08T192853.png
security:
- kind: authentication
  name: Artbook Society Authentication
  slug: artbooksociety-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Artbook Society Domain Security
  slug: artbooksociety-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artbooksociety-com
tags:
- Art
- Publishing
- Books
- Photography
- Marketplace
website: https://www.artbooksociety.com/
---
