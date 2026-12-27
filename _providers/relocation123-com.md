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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guides and information for international relocation
  name: Relocation Guides
  slug: relocation-guides
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/relocation123-com/llms/relocation123-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relocation123-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/relocation123-com/well-known/relocation123-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relocation123-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/relocation123-com/hosts/relocation123-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relocation123-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/relocation123-com/vendors/relocation123-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relocation123-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relocation123.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relocation123.com/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://relocation123.com/en/guides
- group: auth
  href: https://artifacts.apis.io/relocation123-com/security/relocation123-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relocation123-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relocation123.com/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.relocation123.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Relocation123 provides comprehensive moving abroad guides, customs and import regulations, verified mover listings, and immigration assistance across more than 150 countries. The platform supports 21 languages and offers detailed country-specific information, helping individuals and families navigate the complexities of international relocation with confidence and ease.
layout: provider
modified: '2026-11-22'
name: Relocation123
nav: Providers
network: true
overview: 'Relocation123 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Relocation, Moving Abroad, Customs, Immigration, and Guides.


  Relocation123''s developer surface includes documentation and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relocation123 Domain Security
  slug: relocation123-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: relocation123-com
tags:
- Relocation
- Moving Abroad
- Customs
- Immigration
- Guides
website: https://relocation123.com/
---
