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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Calaxy provides a decentralized social platform API for creators and communities.
  name: Calaxy API
  slug: calaxy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/calaxy/well-known/calaxy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calaxy-well-known.yml
- group: other
  href: https://artifacts.apis.io/calaxy/hosts/calaxy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calaxy-hosts.yml
- group: other
  href: https://artifacts.apis.io/calaxy/vendors/calaxy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calaxy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/calaxy/security/calaxy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calaxy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calaxy.com
- group: docs
  title: ''
  type: Documentation
  url: https://calaxy.com/blog
- group: company
  title: ''
  type: Blog
  url: https://calaxy.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calaxy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calaxy.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/calaxy/terms/calaxy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calaxy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calaxy/privacy/calaxy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calaxy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calaxy/eligibility/calaxy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calaxy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calaxy/ai-preferences/calaxy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calaxy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calaxy/data-license/calaxy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calaxy-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: The provider's documentation is HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://calaxy.com/blog
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Calaxy is a decentralized social platform that empowers creators, communities, and brands to build and own their own Worlds—standalone social apps. Launched in 2025, it offers tools for audience engagement, content monetization, and cross‑network interoperability, aiming to free the internet one World at a time.
image: https://framerusercontent.com/assets/MQZ7bXN5YT9U4COx2lOJTALokI.png
layout: provider
modified: '2026-10-06'
name: Calaxy
nav: Providers
network: true
overview: 'Calaxy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized, Social, Platform, Creator Economy, and Community.


  Calaxy''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calaxy/calaxy-2026-12-08T195156.png
security:
- kind: domain-security
  name: Calaxy Domain Security
  slug: calaxy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calaxy
tags:
- Decentralized
- Social
- Platform
- Creator Economy
- Community
website: https://calaxy.com
---
