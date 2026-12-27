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
  href: https://artifacts.apis.io/redcom/llms/redcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redcom-llms.txt
- group: other
  href: https://artifacts.apis.io/redcom/hosts/redcom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redcom-hosts.yml
- group: other
  href: https://artifacts.apis.io/redcom/vendors/redcom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redcom-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redcom.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redcom.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.redcom.com/news/?_categories=announcements
- group: other
  title: ''
  type: Leadership
  url: https://www.redcom.com/team/
- group: auth
  href: https://artifacts.apis.io/redcom/security/redcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.redcom.com
coverage:
  checked: '2026-12-20'
  detail: No machine‑readable API specification was found on the provider's website or API host.
  evidence:
  - status: 404
    url: https://www.redcom.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Redcom Laboratories, Inc. provides advanced command and control communications solutions for military, public safety, and enterprise customers. Their portfolio includes secure voice, video, and data platforms, tactical communications kits, and interoperable radio systems. The company emphasizes zero‑trust architecture, secure manufacturing, and compliance with defense standards, serving branches of the U.S. Armed Forces, NATO allies, and emergency response agencies.
image: https://www.redcom.com/wp-content/uploads/2018/10/Home_slider-Military-e1538796254361.jpg
layout: provider
modified: '2026-12-20'
name: Redcom Laboratories, Inc.
nav: Providers
network: true
overview: Redcom Laboratories, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Defense, Secure, and Military.
random_paper: 34
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redcom Laboratories, Inc. Domain Security
  slug: redcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redcom
tags:
- Company
- Communications
- Defense
- Secure
- Military
website: https://www.redcom.com
---
