---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vendooly-com/plans/vendooly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendooly-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vendooly-com/llms/vendooly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendooly-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vendooly-com/well-known/vendooly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vendooly-com-security.txt
- group: auth
  href: https://artifacts.apis.io/vendooly-com/well-known/vendooly-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vendooly-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vendooly-com/well-known/vendooly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vendooly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vendooly-com/hosts/vendooly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vendooly-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://vendooly.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendooly.com/legal/terms.html
- group: operate
  title: ''
  type: StatusPage
  url: https://vendooly.com/status/
- group: start
  title: ''
  type: SignUp
  url: https://vendooly.com/signup.html
- group: auth
  title: ''
  type: Security
  url: https://vendooly.com/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendooly.com/legal/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://vendooly.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://vendooly.com/blog/it/
- group: auth
  href: https://artifacts.apis.io/vendooly-com/security/vendooly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vendooly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vendooly-com/security/vendooly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendooly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendooly.com/
coverage:
  detail: No OpenAPI or other machine-readable contract found on known API hosts.
  evidence:
  - status: 0
    url: https://api.vendooly.com/openapi.json
  - status: 404
    url: https://vendooly.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'vendooly-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://vendooly.com/assets/og-2026-08.png
layout: provider
modified: '2026-11-27'
name: Vendooly
nav: Providers
network: true
overview: 'Vendooly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Amazon, Seller Central, Ads, Artificial Intelligence, and Marketplace.


  Vendooly''s developer surface includes signup flow, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Vendooly Plans Pricing
  plan_count: 12
  slug: vendooly-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vendooly Domain Security
  slug: vendooly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vendooly Vulnerability Disclosure
  slug: vendooly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vendooly-com
tags:
- Amazon
- Seller Central
- Ads
- Artificial Intelligence
- Marketplace
- Multi-Tenant
website: https://vendooly.com/
---
