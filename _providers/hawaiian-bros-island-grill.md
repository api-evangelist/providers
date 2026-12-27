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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/hawaiian-bros-island-grill/hosts/hawaiian-bros-island-grill-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hawaiian-bros-island-grill-hosts.yml
- group: other
  href: https://artifacts.apis.io/hawaiian-bros-island-grill/vendors/hawaiian-bros-island-grill-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hawaiian-bros-island-grill-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hawaiianbros.com/rewards/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hawaiianbros.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.hawaiianbros.com/franchising/blog
- group: auth
  href: https://artifacts.apis.io/hawaiian-bros-island-grill/security/hawaiian-bros-island-grill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawaiian-bros-island-grill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hawaiianbros.com/
coverage:
  checked: '2026-12-03'
  detail: Hawaiian Bros Island Grill is a restaurant chain with no public API surface.
  evidence:
  - status: 200
    url: https://www.hawaiianbros.com/
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Hawaiian Bros Island Grill is a fast‑casual restaurant chain offering island‑inspired plate lunches, catering, and rewards. Founded on the Aloha spirit, the brand emphasizes generous portions, community engagement, and a digital ordering experience across its locations in the United States.
image: https://cdn.prod.website-files.com/686bee26fa45eebe8fc6ac54/68a37ee11ea7d857c3a48857_hb-opengraph.png
layout: provider
modified: '2026-12-03'
name: Hawaiian Bros Island Grill
nav: Providers
network: true
overview: 'Hawaiian Bros Island Grill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Catering, Rewards, and Franchising.


  Hawaiian Bros Island Grill''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 7.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/hawaiian-bros-island-grill/hawaiian-bros-island-grill-2026-12-08T214002.png
security:
- kind: domain-security
  name: Hawaiian Bros Island Grill Domain Security
  slug: hawaiian-bros-island-grill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hawaiian-bros-island-grill
tags:
- Catering
- Rewards
- Franchising
website: https://www.hawaiianbros.com/
---
