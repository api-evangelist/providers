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
api_count: 1
apis:
- description: ScentVerdict provides a public API documented in the Guides section.
  name: ScentVerdict API
  slug: scentverdict-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scentverdict-com/llms/scentverdict-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scentverdict-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scentverdict-com/hosts/scentverdict-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scentverdict-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scentverdict-com/vendors/scentverdict-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scentverdict-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scentverdict.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scentverdict.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://scentverdict.com/about/team
- group: docs
  title: ''
  type: Documentation
  url: https://dev.scentverdict.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scentverdict
- group: auth
  href: https://artifacts.apis.io/scentverdict-com/security/scentverdict-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scentverdict-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scentverdict.com/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://scentverdict.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: ScentVerdict provides independent, data‑driven verdicts on perfumes, helping users decide what to buy and where to purchase at the best price. The platform classifies each fragrance as Favourite, Statement, or Acquired, offers price comparisons from verified retailers, and supplies detailed note‑by‑note breakdowns. It aims to cut through noisy reviews with transparent reasoning, no sponsored rankings, and editor‑reviewed content.
image: https://scentverdict.com/images/og/og-default.jpg?v=7
layout: provider
modified: '2026-11-23'
name: ScentVerdict
nav: Providers
network: true
overview: 'ScentVerdict is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Perfume, Fragrance, Reviews, Community, and Retailers.


  ScentVerdict''s developer surface includes documentation and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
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
security:
- kind: domain-security
  name: ScentVerdict Domain Security
  slug: scentverdict-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scentverdict-com
tags:
- Perfume
- Fragrance
- Reviews
- Community
- Retailers
- Guides
- Tools
website: https://scentverdict.com/
---
