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
- group: design
  href: https://artifacts.apis.io/intertrust-technologies/conformance/intertrust-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intertrust-technologies-conformance.yml
- group: other
  href: https://artifacts.apis.io/intertrust-technologies/hosts/intertrust-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intertrust-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/intertrust-technologies/vendors/intertrust-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intertrust-technologies-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.intertrust.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.intertrust.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.intertrust.com/leadership/
- group: auth
  href: https://artifacts.apis.io/intertrust-technologies/security/intertrust-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intertrust-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intertrust.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.intertrust.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.intertrust.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intertrust.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intertrust.com/terms-conditions/
coverage:
  checked: '2026-12-04'
  detail: Documentation pages exist but provide no machine‑readable OpenAPI/GraphQL/AsyncAPI specifications.
  evidence:
  - status: 200
    url: https://www.intertrust.com/resources/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InterTrust Technologies provides security, digital identity, and rights management solutions for connected devices and media. Their platform secures IoT, energy infrastructure, and content distribution, offering DRM, device authentication, and data protection services to enterprises worldwide.
image: https://www.intertrust.com/wp-content/uploads/2023/11/Website_Social_Homepage_1200x628px-1-1.jpg
layout: provider
modified: '2026-12-04'
name: InterTrust Technologies
nav: Providers
network: true
overview: 'InterTrust Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, IoT, Energy, and Digital Identity.


  InterTrust Technologies'' developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intertrust-technologies/intertrust-technologies-2026-12-08T220957.png
security:
- kind: domain-security
  name: InterTrust Technologies Domain Security
  slug: intertrust-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intertrust-technologies
tags:
- Company
- Security
- IoT
- Energy
- Digital Identity
website: https://www.intertrust.com
---
