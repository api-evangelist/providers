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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/herb-n-eden/hosts/herb-n-eden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/herb-n-eden-hosts.yml
- group: other
  href: https://artifacts.apis.io/herb-n-eden/vendors/herb-n-eden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/herb-n-eden-vendors.yml
- group: auth
  href: https://artifacts.apis.io/herb-n-eden/security/herb-n-eden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herb-n-eden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-03'
  detail: Herb'N Eden operates a Shopify storefront with no public API surface.
  evidence:
  - status: 200
    url: https://www.herbneden.com
  reason: tenant-only
  state: none
created: '2026-12-03'
description: Herb'N Eden is a private company operating in the agricultural technology sector, focusing on sustainable herb cultivation and distribution. The company provides services and products related to the growth, processing, and sale of specialty herbs, leveraging modern farming techniques and digital platforms to connect growers with consumers. While detailed public information is limited, Herb'N Eden appears in secondary-market listings and is associated with private market platforms that facilitate secondary transactions of private company equity.
layout: provider
modified: '2026-12-03'
name: Herb'N Eden
nav: Providers
network: true
overview: Herb'N Eden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 29
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 0.0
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
  previous_composite: 1.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herb-n-eden/herb-n-eden-2026-12-08T214431.png
security:
- kind: domain-security
  name: Herb'N Eden Domain Security
  slug: herb-n-eden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herb-n-eden
tags:
- Company
website: https://www.nasdaqprivatemarket.com/
---
