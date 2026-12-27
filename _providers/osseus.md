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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://osseus.ai
- group: company
  title: ''
  type: Blog
  url: https://osseus.ai/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.osseus.ai
- group: auth
  href: https://artifacts.apis.io/osseus/security/osseus-trust-center.yml
  title: ''
  type: Compliance
  url: security/osseus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/osseus/security/osseus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osseus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/osseus/llms/osseus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osseus-llms.txt
created: '2026-07-17'
description: Osseus is a secure research intelligence platform - "the secure research brain for R&D" - that connects the tools teams already use, scattered documents, and the knowledge in people's heads into one permissioned research brain. Permission-aware AI agents surface relevant evidence, experts, and next actions; proactive watchers flag integration issues and repeated work before costly mistakes; and background automations run across connected systems. The company also exposes a memory API for connecting internal agents to a governed evidence layer. Osseus (Y Combinator S2026) was founded by Anish Mariathasan and Ayush Patel and serves R&D teams across aerospace, automotive, robotics, electronics, pharma, and biotech.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osseus.png
layout: provider
modified: '2026-07-20'
name: Osseus
nav: Providers
network: true
overview: 'Osseus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research Intelligence, Knowledge Management, AI Agents, and R&D.


  Osseus'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osseus/osseus-2026-08-07T191015.png
security:
- kind: domain-security
  name: Osseus Domain Security
  slug: osseus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Osseus Trust Center
  slug: osseus-trust-center
  summary_line: SOC 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023, HIPAA, GDPR
slug: osseus
tags:
- Company
- Research Intelligence
- Knowledge Management
- AI Agents
- R&D
- Security
- Memory API
website: https://osseus.ai
---
