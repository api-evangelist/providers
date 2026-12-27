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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/chift/well-known/chift-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chift-status-security.txt
- group: agent
  href: https://artifacts.apis.io/chift/llms/chift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chift-llms.txt
- group: other
  href: https://artifacts.apis.io/chift/a2a/chift-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chift-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chift/well-known/chift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chift-well-known.yml
- group: other
  href: https://artifacts.apis.io/chift/hosts/chift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chift-hosts.yml
- group: other
  href: https://artifacts.apis.io/chift/vendors/chift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chift-vendors.yml
- group: build
  href: https://artifacts.apis.io/chift/packages/chift-packages.yml
  title: ''
  type: SDKs
  url: packages/chift-packages.yml
- group: build
  href: https://artifacts.apis.io/chift/packages/chift-packages.yml
  title: ''
  type: Packages
  url: packages/chift-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chift.eu/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chift.eu/
- group: auth
  title: ''
  type: Security
  url: https://www.chift.eu/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chift.eu/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.chift.eu/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chift.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.chift.eu\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chift.eu/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/chift/security/chift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chift.eu/
- group: other
  href: https://artifacts.apis.io/chift/privacy/chift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chift-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chift.eu/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.chift.eu/.well-known/skills/index.json
created: '2026-10-20'
description: Chift provides a unified API platform that connects accounting, POS, payment, PMS, e‑commerce and invoicing systems. It offers ready‑made bidirectional data flows, real‑time synchronization, and AI‑ready endpoints, enabling developers to integrate financial tools quickly and securely across Europe.
image: https://cdn.prod.website-files.com/6a660f0114a0e9b02b687041/6a660f0114a0e9b02b6870d1_37891d9a1e9909e69bbbcf930fe85429_OpenGraph-placeholder.jpg
layout: provider
modified: '2026-10-20'
name: Chift
nav: Providers
network: true
overview: 'Chift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Fintech, and Automation.


  Chift''s developer surface includes engineering blog, documentation, API reference, and 18 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chift/chift-2026-11-03T124030.png
security:
- kind: domain-security
  name: Chift Domain Security
  slug: chift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chift
tags:
- Company
- Integration
- Fintech
- Automation
website: https://chift.eu/
---
