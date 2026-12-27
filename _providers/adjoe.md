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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/adjoe/llms/adjoe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adjoe-llms.txt
- group: other
  href: https://artifacts.apis.io/adjoe/hosts/adjoe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adjoe-hosts.yml
- group: other
  href: https://artifacts.apis.io/adjoe/vendors/adjoe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adjoe-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adjoe.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adjoe.io/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adjoeio
- group: start
  title: ''
  type: GettingStarted
  url: https://test-docs.adjoe.zone/rewarded-solutions/sdks/4.x/studio/best-practices/setup/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adjoe.io/
- group: auth
  href: https://artifacts.apis.io/adjoe/security/adjoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adjoe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adjoe.io/
- group: company
  title: ''
  type: Blog
  url: https://adjoe.io/blog/
- group: other
  href: https://artifacts.apis.io/adjoe/privacy/adjoe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adjoe-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adjoeio/adjoe-playtime-ai-toolkit
coverage:
  checked: '2026-10-28'
  detail: Docs site renders HTML via Docusaurus and does not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.adjoe.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: adjoe is a fast-growing adtech company that provides advertising, monetization, loyalty, and playtime solutions for mobile apps. It helps advertisers, publishers, and brands reach their app growth and revenue goals through innovative ad technologies and data-driven insights.
image: https://adjoe.io/wp-content/uploads/2025/05/adjoe.io-eng-1.png?wsr
layout: provider
modified: '2026-10-28'
name: adjoe (playtime rewards)
nav: Providers
network: true
overview: 'adjoe (playtime rewards) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Monetization, Loyalty, Mobile Gaming, and SDK.


  adjoe (playtime rewards)''s developer surface includes getting-started guide, documentation, engineering blog, and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.4
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adjoe/adjoe-2026-11-03T120259.png
security:
- kind: domain-security
  name: adjoe (playtime rewards) Domain Security
  slug: adjoe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adjoe
tags:
- Advertising
- Monetization
- Loyalty
- Mobile Gaming
- SDK
- Supply Side Platform
- Ad Exchange
website: https://adjoe.io/
---
