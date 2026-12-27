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
- description: Help Center for Mobius Materials marketplace, providing documentation for buyers and sellers.
  name: Mobius Materials API
  slug: mobius-materials-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mobius-materials/llms/mobius-materials-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobius-materials-llms.txt
- group: auth
  href: https://artifacts.apis.io/mobius-materials/well-known/mobius-materials-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobius-materials-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/mobius-materials/well-known/mobius-materials-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobius-materials-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobius-materials/hosts/mobius-materials-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mobius-materials-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobius-materials/vendors/mobius-materials-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mobius-materials-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mobiusmaterials.com/terms-of-sale
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobiusmaterials.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mobiusmaterials.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.mobiusmaterials.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobiusmaterials.com/
- group: auth
  href: https://artifacts.apis.io/mobius-materials/security/mobius-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobius-materials-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobiusmaterials.com
coverage:
  checked: '2026-12-22'
  detail: Documentation pages exist but no machine‑readable API spec was found.
  evidence:
  - status: 404
    url: https://api.mobiusmaterials.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Mobius Materials is a trusted marketplace for electronic components, offering buyers and sellers rapid access to a wide range of chips and parts with typical lead times of two weeks. The platform emphasizes price transparency, quality verification, and a 100% Mobius‑verified guarantee, aiming to reduce procurement costs and accelerate product development for hardware engineers and manufacturers.
image: https://cdn.prod.website-files.com/6595f1b92b5c3b8bbc40b9cb/6667011a9cb588db29f7bfb2_Mobius%20OG%3Aimage.png
layout: provider
modified: '2026-12-21'
name: Mobius Materials
nav: Providers
network: true
overview: 'Mobius Materials is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Electronics, Components, and Procurement.


  Mobius Materials'' developer surface includes engineering blog, documentation, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mobius Materials Domain Security
  slug: mobius-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobius-materials
tags:
- Company
- Marketplace
- Electronics
- Components
- Procurement
website: https://www.mobiusmaterials.com
---
