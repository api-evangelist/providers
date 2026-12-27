---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/warp-sciences/llms/warp-sciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warp-sciences-llms.txt
- group: other
  href: https://artifacts.apis.io/warp-sciences/hosts/warp-sciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/warp-sciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/warp-sciences/vendors/warp-sciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/warp-sciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/warp-sciences/security/warp-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warp-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warp.xyz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warp.xyz/privacy
- group: other
  title: ''
  type: Leadership
  url: https://warp.xyz/team
- group: company
  title: ''
  type: Careers
  url: https://warp.xyz/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warp-sciences/
- group: other
  title: ''
  type: X
  url: https://x.com/warpsciences
created: '2026-12-24'
description: Warp Sciences (warp.xyz) is an AI-driven U.S. chemistry contract research organization (CRO) that helps drug discovery teams turn AI-designed molecules into compounds they can test. It combines expert chemists, AI and robotics in automated labs that learn from every experiment, shortening the make-test-learn loop of medicinal chemistry. Backed by Menlo Ventures. The company publishes no public developer API, documentation or developer portal on its site.
image: https://warp.xyz/og-image.png
layout: provider
modified: '2026-12-24'
name: Warp Sciences
nav: Providers
network: true
overview: Warp Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Discovery, Contract Research Organization, Chemistry, and Artificial Intelligence.
plans:
- name: Warp Sciences Plans Pricing
  plan_count: 0
  slug: warp-sciences-plans-pricing
random_paper: 12
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Warp Sciences Domain Security
  slug: warp-sciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: warp-sciences
tags:
- Company
- Drug Discovery
- Contract Research Organization
- Chemistry
- Artificial Intelligence
- Robotics
- Lab Automation
- Biotechnology
website: https://warp.xyz
---
