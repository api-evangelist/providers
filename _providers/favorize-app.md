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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for integrating wishlist functionality, allowing shops to embed wishlist buttons, manage domains, and access API credentials.
  name: Favorize API
  slug: favorize-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/favorize-app/conformance/favorize-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/favorize-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/favorize-app/hosts/favorize-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/favorize-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/favorize-app/vendors/favorize-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/favorize-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://favorize.app/support
- group: build
  title: ''
  type: SDKs
  url: https://favorize.app/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://favorize.app/developers
- group: auth
  href: https://artifacts.apis.io/favorize-app/security/favorize-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favorize-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://favorize.app/
- group: docs
  title: ''
  type: Documentation
  url: https://favorize.app/en/developers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://favorize.app/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://favorize.app/en/terms/
created: '2026-11-07'
description: Favorize is a wishlist sharing platform that lets users create, share, and collaborate on wishlists for any occasion. It offers AI‑generated gift suggestions, cross‑platform access via web, mobile apps, browser extensions, and integrations for e‑commerce platforms. The service emphasizes privacy, supports GDPR and CCPA compliance, and provides a developer portal with SDKs and API access for shops to embed wishlist functionality.
image: https://favorize.app/og-image?title=Favorize%20%E2%80%94%20Your%20Wishlists%2C%20Shared&subtitle=Create%20wishlists%2C%20share%20with%20friends%20and%20family%2C%20and%20discover%20the%20perfect%20gift%20ideas.&fallback=https%3A%2F%2Ffavorize.app%2Ficons%2FIcon-512.png
layout: provider
modified: '2026-11-07'
name: Favorize
nav: Providers
network: true
overview: 'Favorize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wishlist, E-Commerce, Artificial Intelligence, Privacy, and Collaboration.


  Favorize''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Favorize Domain Security
  slug: favorize-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: favorize-app
tags:
- Wishlist
- E-Commerce
- Artificial Intelligence
- Privacy
- Collaboration
website: https://favorize.app/
---
