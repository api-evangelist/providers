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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pga-com/llms/pga-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pga-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pga-com/well-known/pga-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pga-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/pga-com/well-known/pga-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pga-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pga-com/hosts/pga-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pga-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pga-com/vendors/pga-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pga-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.pga.com/pga-of-america/terms
- group: operate
  title: ''
  type: Support
  url: https://support.pga.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pga.com/pga-of-america/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.pga.com/
- group: auth
  href: https://artifacts.apis.io/pga-com/security/pga-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pga-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pga.com/
created: '2026-11-20'
description: PGA of America is one of the world’s largest sports organizations, representing over 30,000 golf professionals. It promotes the game of golf through tournaments, education, membership programs, and community outreach, fostering growth, inclusion, and excellence across amateur and professional levels.
image: https://images.ctfassets.net/56u5qdsjym8c/23o9LaPtCTuseLrhsmZw1B/839d204a49af78392f0cef42abad6f82/PGAA_Logo_4C.jpg
layout: provider
modified: '2026-11-20'
name: PGA of America
nav: Providers
network: true
overview: 'PGA of America is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Golf, Membership, and Event.


  PGA of America''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.89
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
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PGA of America Domain Security
  slug: pga-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pga-com
tags:
- Company
- Sports
- Golf
- Membership
- Event
website: https://pga.com/
---
