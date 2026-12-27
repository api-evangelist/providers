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
- group: agent
  href: https://artifacts.apis.io/iconiccls-com/llms/iconiccls-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iconiccls-com-llms.txt
- group: other
  href: https://artifacts.apis.io/iconiccls-com/hosts/iconiccls-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iconiccls-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iconiccls-com/vendors/iconiccls-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iconiccls-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iconiccls.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iconiccls.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.iconiccls.com/blog
- group: auth
  href: https://artifacts.apis.io/iconiccls-com/security/iconiccls-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconiccls-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iconiccls.com/
coverage:
  checked: '2026-11-12'
  detail: MCP endpoint requires POST, blocking contract discovery
  evidence:
  - status: 405
    url: https://reserve.iconiccls.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-12'
description: Iconic CLS provides private chauffeur and concierge services in Los Angeles, offering executive transportation with personally reviewed requests, direct accountability, and trusted service for executives, families, and assistants. The company emphasizes assigned drivers, high reliability, and premium customer experience.
image: https://cdn.prod.website-files.com/69ceb52ccc2e638aa36c0bce/69d5416a4cdaea06a3a4f588_Service%20Image-3.webp
layout: provider
modified: '2026-11-12'
name: Iconic CLS
nav: Providers
network: true
overview: 'Iconic CLS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chauffeur, Concierge, Los Angeles, and Private Transport.


  Iconic CLS''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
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
screenshot: https://apis.io/screenshots/iconiccls-com/iconiccls-com-2026-12-08T215821.png
security:
- kind: domain-security
  name: Iconic CLS Domain Security
  slug: iconiccls-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iconiccls-com
tags:
- Company
- Chauffeur
- Concierge
- Los Angeles
- Private Transport
website: https://iconiccls.com/
---
