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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/inriver/well-known/inriver-inriver-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inriver-inriver-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://trust.inriver.com/
- group: auth
  href: https://artifacts.apis.io/inriver/security/inriver-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/inriver-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/inriver/llms/inriver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inriver-llms.txt
- group: auth
  href: https://artifacts.apis.io/inriver/well-known/inriver-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inriver-www-security.txt
- group: auth
  href: https://artifacts.apis.io/inriver/well-known/inriver-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inriver-security.txt
- group: agent
  href: https://artifacts.apis.io/inriver/well-known/inriver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inriver-well-known.yml
- group: other
  href: https://artifacts.apis.io/inriver/hosts/inriver-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inriver-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inriver.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inriver.com/product/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://www.inriver.com/News
- group: start
  title: ''
  type: Login
  url: https://www.inriver.com/Login
- group: company
  title: ''
  type: Blog
  url: https://www.inriver.com/Blog
- group: auth
  href: https://artifacts.apis.io/inriver/security/inriver-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inriver-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inriver/security/inriver-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inriver-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inriver/security/inriver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inriver-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inriver.com/
coverage:
  checked: '2026-11-16'
  detail: No machine‑readable API specification was found on the provider’s website or documented hosts.
  evidence:
  - status: 200
    url: https://www.inriver.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Inriver provides a leading Product Information Management (PIM) platform that enables brands, manufacturers, and retailers to centralize, enrich, and distribute product data across all channels. Founded in 2007, Inriver powers over 1,600 global brands, offering AI‑enhanced content onboarding, digital shelf analytics, and omnichannel solutions to improve product experiences and accelerate time‑to‑market.
image: https://www.inriver.com/wp-content/uploads/2025/10/inriver-logo-badge-light-blue-wave.webp
layout: provider
modified: '2026-11-16'
name: Inriver
nav: Providers
network: true
overview: 'Inriver is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Product Information Management, Artificial Intelligence, Omnichannel, and B2B.


  Inriver''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inriver/inriver-2026-12-08T220709.png
security:
- kind: domain-security
  name: Inriver Domain Security
  slug: inriver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inriver Vulnerability Disclosure
  slug: inriver-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Inriver Trust Center
  slug: inriver-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: inriver
tags:
- Product Information Management
- Artificial Intelligence
- Omnichannel
- B2B
website: https://inriver.com/
---
