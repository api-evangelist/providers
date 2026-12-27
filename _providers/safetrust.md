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
api_count: 1
apis:
- description: Public API documented on Safetrust website, but no machine‑readable contract was found.
  name: Safetrust API
  slug: safetrust-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/safetrust/vendors/safetrust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safetrust-vendors.yml
- group: agent
  href: https://artifacts.apis.io/safetrust/llms/safetrust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safetrust-llms.txt
- group: agent
  href: https://artifacts.apis.io/safetrust/well-known/safetrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safetrust-well-known.yml
- group: other
  href: https://artifacts.apis.io/safetrust/hosts/safetrust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safetrust-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safetrust.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.safetrust.com/hc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safetrust.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.safetrust.com/media/safetrust-mobile-access-module-2/
- group: other
  title: ''
  type: Leadership
  url: https://www.safetrust.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.safetrust.com/category/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Safetrust
- group: auth
  href: https://artifacts.apis.io/safetrust/security/safetrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safetrust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safetrust.com
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered.
  evidence:
  - status: 200
    url: https://www.safetrust.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Safetrust Inc provides touchless identity solutions that enable secure, hands‑free access to physical spaces and digital services. Their platform combines neural sensors, credential wallets, and IoT devices to deliver frictionless authentication for enterprises, commercial real‑estate, education, and government sectors. By leveraging secure credential storage and web provisioning, Safetrust allows employees and visitors to authenticate via smartphones, wearables, or dedicated sensors without physical contact, enhancing security and user experience across a range of environments.
image: https://www.safetrust.com/wp-content/uploads/2020/05/safetrust-og.jpg
layout: provider
modified: '2026-12-17'
name: Safetrust
nav: Providers
network: true
overview: 'Safetrust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Access Control, IoT, and Enterprise.


  Safetrust''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safetrust Domain Security
  slug: safetrust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: safetrust
tags:
- Company
- Identity
- Access Control
- IoT
- Enterprise
website: https://safetrust.com
---
