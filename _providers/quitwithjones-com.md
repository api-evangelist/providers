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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/quitwithjones-com/llms/quitwithjones-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quitwithjones-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/quitwithjones-com/well-known/quitwithjones-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quitwithjones-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/quitwithjones-com/hosts/quitwithjones-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quitwithjones-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quitwithjones-com/vendors/quitwithjones-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quitwithjones-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://quitwithjones.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/quitwithjones-com/security/quitwithjones-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quitwithjones-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quitwithjones.com
coverage:
  checked: '2026-10-26'
  detail: No public API contract or developer documentation was found on the provider's site.
  evidence:
  - status: 404
    url: https://quitwithjones.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Jones provides nicotine replacement therapy products and a social app designed to help users quit vaping and smoking. The platform offers nicotine mints, behavioral support, and a community-driven experience to aid cessation, reflecting its mission to promote healthier lifestyles through accessible digital tools.
image: https://quitwithjones.com/cdn/shop/files/Screenshot_2026-07-08_at_5.01.53_PM.png?v=1783614286
layout: provider
modified: '2026-10-25'
name: Jones
nav: Providers
network: true
overview: Jones is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nicotine Replacement Therapy, Health App, FDA-Approved, and Behavioral Support.
random_paper: 2
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quitwithjones-com/quitwithjones-com-2026-11-03T141905.png
security:
- kind: domain-security
  name: Jones Domain Security
  slug: quitwithjones-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quitwithjones-com
tags:
- Nicotine Replacement Therapy
- Health App
- FDA-Approved
- Behavioral Support
website: https://quitwithjones.com
---
