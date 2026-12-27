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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Synchtank API documentation portal
  name: Synchtank API
  slug: synchtank-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/synchtank/llms/synchtank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synchtank-llms.txt
- group: agent
  href: https://artifacts.apis.io/synchtank/well-known/synchtank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synchtank-well-known.yml
- group: other
  href: https://artifacts.apis.io/synchtank/hosts/synchtank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synchtank-hosts.yml
- group: other
  href: https://artifacts.apis.io/synchtank/vendors/synchtank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synchtank-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.synchtank.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synchtank.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/synchtank/security/synchtank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synchtank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synchtank.com
coverage:
  checked: '2026-12-22'
  detail: Documentation page https://api.us-st.synchtank.net/apidoc provides HTML but no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.us-st.synchtank.net/apidoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Synchtank provides a comprehensive music rights management platform that helps record labels, music publishers, production music libraries, and broadcasters manage assets, metadata, licensing, delivery, and royalties at scale. The solution enables organizations to simplify operations, strengthen control, and unlock value from their music catalogs, supporting over 54 million assets globally. Synchtank’s platform offers features such as sync licensing, royalty management, data delivery, and extensive reporting, catering to the complex needs of the music industry.
image: https://static.wixstatic.com/media/238b1d_89d45968f6f24f82a8aee3f40d4ae126~mv2.png/v1/fill/w_1350,h_825,al_c/238b1d_89d45968f6f24f82a8aee3f40d4ae126~mv2.png
layout: provider
modified: '2026-12-22'
name: Synchtank
nav: Providers
network: true
overview: Synchtank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Rights Management, Platform, Media, and Software-as-a-Service.
random_paper: 19
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synchtank Domain Security
  slug: synchtank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synchtank
tags:
- Music
- Rights Management
- Platform
- Media
- Software-as-a-Service
website: https://www.synchtank.com
---
