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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/clinikally/llms/clinikally-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clinikally-llms.txt
- group: other
  href: https://artifacts.apis.io/clinikally/hosts/clinikally-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinikally-hosts.yml
- group: build
  href: https://artifacts.apis.io/clinikally/packages/clinikally-packages.yml
  title: ''
  type: SDKs
  url: packages/clinikally-packages.yml
- group: build
  href: https://artifacts.apis.io/clinikally/packages/clinikally-packages.yml
  title: ''
  type: Packages
  url: packages/clinikally-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clinikally.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clinikally.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.clinikally.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clinikally
- group: auth
  href: https://artifacts.apis.io/clinikally/security/clinikally-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinikally-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clinikally.com/
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine‑readable spec was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.clinikally.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Clinikally is India’s digital clinic offering personalized skin and hair care solutions. Users can consult dermatologists online, receive treatment recommendations, and get free delivery of curated skin and hair care products. The platform combines tele‑medicine with e‑commerce to provide evidence‑based, effective treatments for a wide range of dermatological concerns, leveraging a network of certified specialists and a curated product line.
image: https://images.clinikally.com/Clinikally-new-logo-white.png
layout: provider
modified: '2026-12-14'
name: Clinikally
nav: Providers
network: true
overview: Clinikally is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Dermatology, Telehealth, E-Commerce, and Skincare.
random_paper: 28
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clinikally Domain Security
  slug: clinikally-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: clinikally
tags:
- Health
- Dermatology
- Telehealth
- E-Commerce
- Skincare
website: https://www.clinikally.com/
---
