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
    agent_card: conformant
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reservoprix-com/plans/reservoprix-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reservoprix-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reservoprix-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://reservoprix.com/termsofservice
- group: agent
  href: https://artifacts.apis.io/reservoprix-com/llms/reservoprix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reservoprix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reservoprix-com/a2a/reservoprix-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reservoprix-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/reservoprix-com/well-known/reservoprix-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reservoprix-com-security.txt
- group: agent
  href: https://artifacts.apis.io/reservoprix-com/well-known/reservoprix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reservoprix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reservoprix-com/hosts/reservoprix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reservoprix-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reservoprix.com/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://reservoprix.com/pricing
- group: auth
  href: https://artifacts.apis.io/reservoprix-com/security/reservoprix-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reservoprix-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reservoprix-com/security/reservoprix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reservoprix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reservoprix.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation endpoint https://reservoprix.com/api-docs redirects to an external site, providing no machine‑readable API spec.
  evidence:
  - status: 302
    url: https://reservoprix.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: reservoPrix is an online auction platform that enables users to sell, auction, and negotiate prices for a wide range of assets including real estate, vehicles, artwork, high-value furniture, electronics, jewelry, and licenses. The service offers both instant and term auctions, providing tools for sellers to set realistic minimum prices and reach buyers through links, social media, or direct invitations. It emphasizes transparent price discovery and fair bidding processes, catering to both individual sellers and businesses seeking efficient asset liquidation.
image: https://reservoprix.com/instaLogo.png
layout: provider
modified: '2026-11-23'
name: reservoPrix
nav: Providers
network: true
overview: 'reservoPrix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Marketplace, Real Estate, and Vehicles.


  reservoPrix''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: reservoPrix Plans Pricing
  plan_count: 2
  slug: reservoprix-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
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
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: reservoPrix Domain Security
  slug: reservoprix-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: reservoPrix Vulnerability Disclosure
  slug: reservoprix-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: reservoprix-com
tags:
- Company
- Auctions
- Marketplace
- Real Estate
- Vehicles
- Art
website: https://reservoprix.com/
---
