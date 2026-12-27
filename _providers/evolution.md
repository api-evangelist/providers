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
api_count: 1
apis:
- description: API reference not publicly documented
  name: Evolution API
  slug: evolution-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/evolution/well-known/evolution-evolution-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evolution-evolution-security.txt
- group: auth
  title: ''
  type: Security
  url: https://evolution.com/vdp-policy
- group: agent
  href: https://artifacts.apis.io/evolution/llms/evolution-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolution-llms.txt
- group: auth
  href: https://artifacts.apis.io/evolution/well-known/evolution-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evolution-security.txt
- group: agent
  href: https://artifacts.apis.io/evolution/well-known/evolution-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evolution-well-known.yml
- group: other
  href: https://artifacts.apis.io/evolution/hosts/evolution-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evolution-hosts.yml
- group: other
  href: https://artifacts.apis.io/evolution/vendors/evolution-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evolution-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evolution.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evolution.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.evolution.com/news
- group: auth
  href: https://artifacts.apis.io/evolution/security/evolution-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evolution-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evolution/security/evolution-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolution-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evolution.com/
coverage:
  checked: '2026-12-01'
  detail: No public OpenAPI or other machine‑readable contract discovered despite a live website.
  evidence:
  - status: 404
    url: https://www.evolution.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Evolution is a leading B2B iGaming technology provider offering live casino, slots, game shows, and streaming solutions for operators. Their platform delivers high‑quality, real‑time gaming experiences, integrating advanced video streaming, dealer interaction, and a comprehensive suite of casino games. Evolution serves operators worldwide, focusing on reliability, regulatory compliance, and innovative gaming content.
image: https://cdn.evolution.com/uploads/new_website_launch_3d2aa65f7a.png
layout: provider
modified: '2026-12-01'
name: Evolution
nav: Providers
network: true
overview: Evolution is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include iGaming, B2B, Live Casino, Streaming, and Gaming Platform.
random_paper: 37
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evolution Domain Security
  slug: evolution-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Evolution Vulnerability Disclosure
  slug: evolution-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: evolution
tags:
- iGaming
- B2B
- Live Casino
- Streaming
- Gaming Platform
website: https://www.evolution.com/
---
