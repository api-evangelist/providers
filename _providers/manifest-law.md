---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic surface behind ManifestOS, gated by the Manifest Law OAuth 2.0 / OpenID Connect authorization server (issuer https://app.manifestlaw.com/api/auth, `api` scope).
  name: ManifestOS API
  slug: manifestos-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://manifestlaw.com/blog
- group: auth
  href: https://artifacts.apis.io/manifest-law/authentication/manifest-law-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manifest-law-authentication.yml
- group: auth
  href: https://artifacts.apis.io/manifest-law/scopes/manifest-law-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/manifest-law-scopes.yml
- group: agent
  href: https://artifacts.apis.io/manifest-law/well-known/manifest-law-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manifest-law-well-known.yml
- group: design
  href: https://artifacts.apis.io/manifest-law/conformance/manifest-law-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manifest-law-conformance.yml
- group: auth
  href: https://artifacts.apis.io/manifest-law/security/manifest-law-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifest-law-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/manifest-law/llms/manifest-law-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manifest-law-llms.txt
- group: start
  title: ''
  type: Login
  url: https://app.manifestlaw.com
- group: company
  title: ''
  type: Website
  url: https://manifestlaw.com
created: '2026-07-17'
description: Manifest Law operates ManifestOS, a communication and case management platform for the legal industry, and is backed by Menlo Ventures. The platform exposes a standards-based OAuth 2.0 / OpenID Connect authorization server at app.manifestlaw.com, with an `api` scope for programmatic access and dynamic OAuth client management (`oauth_clients:manage`). This profile was enriched by the API Evangelist pipeline from Manifest Law's public discovery documents; no OpenAPI specification was published at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manifest-law.png
layout: provider
modified: '2026-10-06'
name: Manifest Law
nav: Providers
network: true
overview: 'Manifest Law is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Case Management, and Communications.


  Manifest Law''s developer surface includes engineering blog, authentication, and 7 more developer resources.'
random_paper: 24
scopes:
- name: Manifest Law Scopes
  scope_count: 7
  slug: manifest-law-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manifest-law/manifest-law-2026-07-25T230049.png
security:
- kind: authentication
  name: Manifest Law Authentication
  slug: manifest-law-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Manifest Law Domain Security
  slug: manifest-law-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manifest-law
tags:
- Company
- Legal
- Legal Tech
- Case Management
- Communications
- OAuth
- Authentication
website: https://manifestlaw.com
---
