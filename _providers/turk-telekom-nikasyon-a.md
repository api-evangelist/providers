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
    consent_identity: signal
    delegated_identity: served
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/turk-telekom-nikasyon-a/llms/turk-telekom-nikasyon-a-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/turk-telekom-nikasyon-a-llms.txt
- group: agent
  href: https://artifacts.apis.io/turk-telekom-nikasyon-a/well-known/turk-telekom-nikasyon-a-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/turk-telekom-nikasyon-a-well-known.yml
- group: other
  href: https://artifacts.apis.io/turk-telekom-nikasyon-a/hosts/turk-telekom-nikasyon-a-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/turk-telekom-nikasyon-a-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.turktelekom.com.tr/en/privacy-policy-hu
- group: company
  title: ''
  type: Blog
  url: https://www.turktelekom.com.tr/blog
- group: auth
  href: https://artifacts.apis.io/turk-telekom-nikasyon-a/security/turk-telekom-nikasyon-a-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turk-telekom-nikasyon-a-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.turktelekom.com.tr
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.turktelekom.com.tr
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Turk Telekomünikasyon A.Ş is a leading telecommunications provider in Turkey, offering a wide range of services including mobile, fixed-line, broadband internet, and digital solutions for both consumer and enterprise customers. The company focuses on innovation, network expansion, and delivering high-quality connectivity across the country, supporting millions of subscribers and contributing to the digital transformation of Turkey.
image: https://www.turktelekom.com.tr/Assets/img/turk-telekom-og.png
layout: provider
modified: '2026-12-25'
name: Turk Telekomünikasyon A.Ş
nav: Providers
network: true
overview: 'Turk Telekomünikasyon A.Ş is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Turkey, Communications, Mobile, and Broadband.


  Turk Telekomünikasyon A.Ş''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 20.4
      score: 9.8
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Turk Telekomünikasyon A.Ş Domain Security
  slug: turk-telekom-nikasyon-a-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: turk-telekom-nikasyon-a
tags:
- Telecommunications
- Turkey
- Communications
- Mobile
- Broadband
website: https://www.turktelekom.com.tr
---
