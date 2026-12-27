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
  href: https://artifacts.apis.io/seqsense/hosts/seqsense-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seqsense-hosts.yml
- group: other
  href: https://artifacts.apis.io/seqsense/vendors/seqsense-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seqsense-vendors.yml
- group: build
  href: https://artifacts.apis.io/seqsense/packages/seqsense-packages.yml
  title: ''
  type: SDKs
  url: packages/seqsense-packages.yml
- group: build
  href: https://artifacts.apis.io/seqsense/packages/seqsense-packages.yml
  title: ''
  type: Packages
  url: packages/seqsense-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seqsense.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.seqsense.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seqsense
- group: auth
  href: https://artifacts.apis.io/seqsense/security/seqsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seqsense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seqsense.com
coverage:
  checked: '2026-12-21'
  detail: Main website returns a JavaScript shell with no machine‑readable API spec
  evidence:
  - status: 200
    url: https://www.seqsense.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Seqsense株式会社は、自律移動ロボットとクラウド技術を融合した次世代の警備ソリューション・サービスを提供します。The company develops autonomous security robots that combine advanced AI, cloud connectivity, and real‑time monitoring to protect facilities. Their platform offers remote management, incident detection, and integration with existing security systems, targeting enterprises seeking intelligent, scalable surveillance solutions.
image: https://www.seqsense.com/opengraph-image.png
layout: provider
modified: '2026-12-21'
name: Seqsense
nav: Providers
network: true
overview: Seqsense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Robotics, Artificial Intelligence, Cloud, and Surveillance.
random_paper: 31
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.45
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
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
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seqsense Domain Security
  slug: seqsense-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seqsense
tags:
- Security
- Robotics
- Artificial Intelligence
- Cloud
- Surveillance
- Company
website: https://www.seqsense.com
---
