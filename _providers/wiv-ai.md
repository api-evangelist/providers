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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FinOps automation platform API
  name: Wiv API
  slug: wiv-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/wiv-ai/vendors/wiv-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wiv-ai-vendors.yml
- group: operate
  href: https://artifacts.apis.io/wiv-ai/changelog/wiv-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wiv-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/wiv-ai/llms/wiv-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wiv-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/wiv-ai/well-known/wiv-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wiv-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wiv-ai/hosts/wiv-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiv-ai-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wiv.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://wiv.ai/press
- group: start
  title: ''
  type: Login
  url: https://auth.wiv.ai/en/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.wiv.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://wiv.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wiv.ai/
- group: auth
  href: https://artifacts.apis.io/wiv-ai/security/wiv-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiv-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiv.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wiv.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://wiv.ai/terms-of-use
- group: operate
  title: ''
  type: HelpCenter
  url: http://help.wiv.ai
- group: auth
  title: ''
  type: TrustCenter
  url: http://trust.wiv.ai
created: '2026-11-28'
description: Wiv.ai is a FinOps automation platform that leverages AI and community intelligence to help organizations optimize cloud costs, automate FinOps processes, and drive growth. Founded by Roni and Gil, the company focuses on intelligent cloud cost management, offering solutions for MSPs, enterprises, and startups across multiple industries.
image: https://925ee234.delivery.rocketcdn.me/wp-content/uploads/2026/06/Open-graph-image.png
layout: provider
modified: '2026-11-28'
name: Wiv
nav: Providers
network: true
overview: 'Wiv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include FinOps, Cloud Cost, Artificial Intelligence, Automation, and Software-as-a-Service.


  Wiv''s developer surface includes changelog, engineering blog, documentation, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 18.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wiv Domain Security
  slug: wiv-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wiv-ai
tags:
- FinOps
- Cloud Cost
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://wiv.ai/
---
