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
  href: https://artifacts.apis.io/sankhyafarms-com/llms/sankhyafarms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sankhyafarms-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sankhyafarms-com/hosts/sankhyafarms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sankhyafarms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sankhyafarms-com/vendors/sankhyafarms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sankhyafarms-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://sankhyafarms.com/login/
- group: auth
  href: https://artifacts.apis.io/sankhyafarms-com/security/sankhyafarms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sankhyafarms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sankhyafarms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sankhyafarms.com/technical
- group: start
  title: ''
  type: GettingStarted
  url: https://sankhyafarms.com/how-it-works
- group: other
  title: ''
  type: OpenHardware
  url: https://sankhyafarms.com/open-hardware
- group: other
  title: ''
  type: KnowledgeBase
  url: https://sankhyafarms.com/knowledge-base
- group: other
  title: ''
  type: Updates
  url: https://sankhyafarms.com/updates
- group: operate
  title: ''
  type: Contact
  url: https://sankhyafarms.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sankhyafarms.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sankhyafarms.com/privacy
created: '2026-11-23'
description: Sankhya Farms provides a free farm sensor dashboard and open‑hardware platform delivering per‑tree agricultural intelligence. Their system continuously captures soil moisture, EC, pH, temperature and other signals, turning them into real‑time decision support that optimizes irrigation, fertilization and disease management for orchard growers.
image: https://sankhyafarms.com/og-card.jpg
layout: provider
modified: '2026-11-23'
name: Sankhya Farms
nav: Providers
network: true
overview: 'Sankhya Farms is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, IoT, Open Hardware, Data Analytics, and Sustainability.


  Sankhya Farms'' developer surface includes documentation, getting-started guide, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sankhya Farms Domain Security
  slug: sankhyafarms-com-domain-security
  summary_line: TLSv1.3
slug: sankhyafarms-com
tags:
- Agriculture
- IoT
- Open Hardware
- Data Analytics
- Sustainability
website: https://sankhyafarms.com/
---
