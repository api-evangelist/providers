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
- description: API reference for T-Mobile CZ services as listed on their website.
  name: T-Mobile CZ API
  slug: t-mobile-cz-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/t-mobile-cz/llms/t-mobile-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/t-mobile-cz-llms.txt
- group: auth
  href: https://artifacts.apis.io/t-mobile-cz/well-known/t-mobile-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/t-mobile-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/t-mobile-cz/well-known/t-mobile-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/t-mobile-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/t-mobile-cz/hosts/t-mobile-cz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/t-mobile-cz-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://eshop.t-mobile.cz/security
- group: company
  title: ''
  type: Blog
  url: https://www.t-mobile.cz/blog/
- group: auth
  href: https://artifacts.apis.io/t-mobile-cz/security/t-mobile-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/t-mobile-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/t-mobile-cz/security/t-mobile-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-mobile-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.t-mobile.cz/
coverage:
  checked: '2026-12-21'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL or AsyncAPI spec was found.
  evidence:
  - status: 401
    url: https://sso.t-mobile.cz/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: T-Mobile CZ is a Czech telecommunications provider offering mobile, fixed-line, and broadband services. It operates under the T-Mobile brand in the Czech Republic, providing consumer and business solutions such as mobile plans, 5G, internet, TV, and IoT services. The company focuses on reliable connectivity, digital services, and customer support across the region.
image: https://www.t-mobile.cz/documents/1464127/0/og-image-homepage.jpg/b3989be7-2b02-2359-5e69-7b9e32b6cd10?version=1.0&t=1763121144655&imagePreview=1
layout: provider
modified: '2026-12-20'
name: T-Mobile CZ
nav: Providers
network: true
overview: 'T-Mobile CZ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, Broadband, and Czech Republic.


  T-Mobile CZ''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 20.4
      score: 14.3
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T-Mobile CZ Domain Security
  slug: t-mobile-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: T-Mobile CZ Vulnerability Disclosure
  slug: t-mobile-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: t-mobile-cz
tags:
- Company
- Telecommunications
- Mobile
- Broadband
- Czech Republic
website: https://www.t-mobile.cz/
---
