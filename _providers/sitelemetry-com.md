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
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://sitelemetry.com/support
- group: agent
  href: https://artifacts.apis.io/sitelemetry-com/llms/sitelemetry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitelemetry-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sitelemetry-com/well-known/sitelemetry-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sitelemetry-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sitelemetry-com/well-known/sitelemetry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitelemetry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitelemetry-com/hosts/sitelemetry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitelemetry-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sitelemetry-com/security/sitelemetry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitelemetry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitelemetry-com/security/sitelemetry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitelemetry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitelemetry.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sitelemetry.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sitelemetry.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitelemetry.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitelemetry.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://sitelemetry.com/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sitelemetry.com/mcp
  - status: 200
    url: https://sitelemetry.com/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Sitelemetry provides an AI-powered website audit platform that evaluates security, technical SEO, AI visibility, accessibility, performance, and integrations. It offers continuous monitoring, evidence vaults, and actionable insights to help organizations improve their web presence and protect against vulnerabilities. Users can obtain free launch scores and explore detailed health reports across multiple dimensions.
image: https://sitelemetry.com/og.png
layout: provider
modified: '2026-11-25'
name: Sitelemetry
nav: Providers
network: true
overview: 'Sitelemetry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, SEO, Web Audit, and Platform.


  Sitelemetry''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Sitelemetry Plans Pricing
  plan_count: 0
  slug: sitelemetry-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sitelemetry Domain Security
  slug: sitelemetry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sitelemetry Vulnerability Disclosure
  slug: sitelemetry-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sitelemetry-com
tags:
- Artificial Intelligence
- Security
- SEO
- Web Audit
- Platform
website: https://sitelemetry.com/
---
