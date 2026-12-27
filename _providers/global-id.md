---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://global.id
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.global.id/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globalid
- group: auth
  href: https://artifacts.apis.io/global-id/authentication/global-id-authentication.yml
  title: ''
  type: Authentication
  url: authentication/global-id-authentication.yml
- group: build
  href: https://artifacts.apis.io/global-id/packages/global-id-packages.yml
  title: ''
  type: Packages
  url: packages/global-id-packages.yml
- group: build
  href: https://artifacts.apis.io/global-id/packages/global-id-packages.yml
  title: ''
  type: SDKs
  url: packages/global-id-packages.yml
- group: agent
  href: https://artifacts.apis.io/global-id/well-known/global-id-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/global-id-well-known.yml
- group: auth
  href: https://artifacts.apis.io/global-id/security/global-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-id-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/global-id/llms/global-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/global-id-llms.txt
created: '2026-07-17'
description: GlobaliD (global.id) is a decentralized digital-identity platform that lets people create a portable, self-sovereign identity and lets developers add "Sign in with GlobaliD" login, issue verifiable credentials, and verify identity claims (such as proof of being 18+) through server-side issuer and verifier toolkits built on Hyperledger Aries. Developers create apps in the invitation-based developer portal to obtain OAuth2 client credentials, then integrate using the official @globalid npm SDKs. Surfaced in the API Evangelist network as a portfolio company of 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/global-id.png
layout: provider
modified: '2026-07-19'
name: Global ID
nav: Providers
network: true
overview: 'Global ID is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Digital Identity, Decentralized Identity, and Self-Sovereign Identity.


  Global ID''s developer surface includes authentication and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/global-id/global-id-2026-07-25T215912.png
security:
- kind: authentication
  name: Global ID Authentication
  slug: global-id-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Global ID Domain Security
  slug: global-id-domain-security
  summary_line: TLSv1.3 · DMARC
slug: global-id
tags:
- Company
- Identity
- Digital Identity
- Decentralized Identity
- Self-Sovereign Identity
- Verifiable Credentials
- Authentication
- OAuth
website: https://global.id
---
