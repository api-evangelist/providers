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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Linkby provides a performance PR platform; API details are not publicly documented.
  name: Linkby API
  slug: linkby-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/linkby/plans/linkby-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkby-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/linkby/hosts/linkby-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkby-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkby/vendors/linkby-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkby-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linkby/security/linkby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-06'
  detail: Cloudflare bot challenge blocks access to the homepage and docs, preventing retrieval of machine‑readable specifications.
  evidence:
  - status: 200
    url: https://linkby.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: 'Linkby is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-05'
name: Linkby
nav: Providers
network: true
overview: Linkby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
plans:
- name: Linkby Plans Pricing
  plan_count: 2
  slug: linkby-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkby/linkby-2026-12-08T224818.png
security:
- kind: domain-security
  name: Linkby Domain Security
  slug: linkby-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: linkby
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
