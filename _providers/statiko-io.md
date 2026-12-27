---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Statiko provides analytics for public Telegram channels via its developer portal.
  name: Statiko API
  slug: statiko-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/statiko-io/plans/statiko-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statiko-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/statiko-io/llms/statiko-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statiko-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/statiko-io/well-known/statiko-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/statiko-io-security.txt
- group: agent
  href: https://artifacts.apis.io/statiko-io/well-known/statiko-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statiko-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/statiko-io/hosts/statiko-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statiko-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/statiko-io/vendors/statiko-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statiko-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://statiko.io/catalog/browse/security
- group: company
  title: ''
  type: Newsroom
  url: https://statiko.io/catalog/browse/news
- group: start
  title: ''
  type: Login
  url: https://statiko.io/auth/login
- group: auth
  href: https://artifacts.apis.io/statiko-io/security/statiko-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/statiko-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/statiko-io/security/statiko-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statiko-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statiko.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.statiko.io/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://statiko.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://statiko.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statiko.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statiko.io/legal/terms-and-conditions
coverage:
  checked: '2026-11-25'
  detail: Statiko provides a developer portal but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is publicly available.
  evidence:
  - status: error
    url: https://api.statiko.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Statiko is a Telegram transparency platform that tracks post edits, deletions, and provides channel analytics. It offers real‑time monitoring, comprehensive growth metrics, engagement analysis, and competitive intelligence across hundreds of thousands of channels, aiming to bring accountability and radical transparency to the Telegram ecosystem.
image: https://statiko.io/opengraph-image.png?61cea352a313b3fb
layout: provider
modified: '2026-11-25'
name: Statiko
nav: Providers
network: true
overview: 'Statiko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Transparency, Telegram, and Monitoring.


  Statiko''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Statiko Plans Pricing
  plan_count: 3
  slug: statiko-io-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 23.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Statiko Domain Security
  slug: statiko-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Statiko Vulnerability Disclosure
  slug: statiko-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: statiko-io
tags:
- Company
- Analytics
- Transparency
- Telegram
- Monitoring
website: https://statiko.io/
---
