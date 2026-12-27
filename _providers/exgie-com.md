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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/exgie-com/llms/exgie-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exgie-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/exgie-com/well-known/exgie-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exgie-com-security.txt
- group: agent
  href: https://artifacts.apis.io/exgie-com/well-known/exgie-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exgie-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exgie-com/hosts/exgie-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exgie-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://exgie.com/.well-known/security.txt
- group: start
  title: ''
  type: Login
  url: https://exgie.com/Auth/Login
- group: company
  title: ''
  type: Blog
  url: https://exgie.com/blog
- group: auth
  href: https://artifacts.apis.io/exgie-com/security/exgie-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exgie-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exgie-com/security/exgie-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exgie-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exgie.com/
coverage:
  checked: '2026-11-07'
  detail: Exgie.com provides a super app but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://exgie.com/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Exgie provides a super app for e‑commerce, integrating Amazon Selling Partner API, Ads API, multi‑channel fulfillment, logistics, AI‑driven revenue calculator, and open APIs/webhooks. It offers tools for marketplace integration, inventory, shipping, customs, payments, and AI‑powered planning, targeting startups and growing sellers.
image: https://exgie.com/img/og-exgie.png
layout: provider
modified: '2026-11-07'
name: exgie
nav: Providers
network: true
overview: 'exgie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Amazon Integration, Logistics, and Artificial Intelligence.


  exgie''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: exgie Domain Security
  slug: exgie-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: exgie Vulnerability Disclosure
  slug: exgie-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: exgie-com
tags:
- Company
- E-Commerce
- Amazon Integration
- Logistics
- Artificial Intelligence
- Startups
website: https://exgie.com/
---
