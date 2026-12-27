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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/livestockverify-com/llms/livestockverify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livestockverify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/livestockverify-com/well-known/livestockverify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livestockverify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livestockverify-com/hosts/livestockverify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livestockverify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livestockverify-com/vendors/livestockverify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livestockverify-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livestockverify-com/security/livestockverify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livestockverify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livestockverify.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://livestockverify.com/mcp
  - status: 200
    url: https://livestockverify.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: LivestockVerify provides source-dated USDA Packers and Stockyards record checks for livestock buyers, dealers, market agencies, and packers. It offers an online service to verify counterparty information, helping sellers, auction offices, and business teams ensure compliance and reduce risk in livestock transactions.
image: https://livestockverify.com/images/cattle-auction.jpg
layout: provider
modified: '2026-11-17'
name: LivestockVerify
nav: Providers
network: true
overview: LivestockVerify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Livestock, Verification, and USDA.
random_paper: 5
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.28
  coverage:
    artifact_dirs: 8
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
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livestockverify-com/livestockverify-com-2026-12-08T225015.png
security:
- kind: domain-security
  name: LivestockVerify Domain Security
  slug: livestockverify-com-domain-security
  summary_line: TLSv1.3
slug: livestockverify-com
tags:
- Company
- Agriculture
- Livestock
- Verification
- USDA
website: https://livestockverify.com/
---
