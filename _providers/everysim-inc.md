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
    dynamic_client_registration: true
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://everysim.io/en/about-us/news
- group: auth
  href: https://artifacts.apis.io/everysim-inc/security/everysim-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everysim-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/everysim-inc/well-known/everysim-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everysim-inc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/everysim-inc/authentication/everysim-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everysim-inc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everysim-inc/scopes/everysim-inc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everysim-inc-scopes.yml
- group: start
  title: EverySim single sign-on
  type: Login
  url: https://auth.everysim.io/realms/everysim/protocol/openid-connect/auth
- group: company
  title: ''
  type: Website
  url: https://everysim.io
created: '2026-07-17'
description: EverySim Inc. (everysim.io) is a 500 Global-backed company that operates a private, authentication-gated web application. Every public path on everysim.io redirects unauthenticated visitors into a Keycloak-based OpenID Connect / OAuth 2.0 single-sign-on flow (realm "everysim", client "everysim-web", authorization-code with PKCE). As of this profile no public developer API, documentation, SDK, CLI, or developer portal surface was found; the only publicly reachable machine-readable endpoint is the realm's OpenID Connect discovery document on auth.everysim.io. This entry captures the provider's verifiable identity, authentication model, and domain-security posture pending a public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/everysim-inc.png
layout: provider
modified: '2026-10-06'
name: EverySim
nav: Providers
network: true
overview: 'EverySim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Authentication, OAuth, SSO, and Identity.


  EverySim''s developer surface includes engineering blog, authentication, and 5 more developer resources.'
random_paper: 3
scopes:
- name: EverySim Scopes
  scope_count: 13
  slug: everysim-inc-scopes
  summary_line: 13 scopes
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 10.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/everysim-inc/everysim-inc-2026-07-25T213843.png
security:
- kind: authentication
  name: EverySim Authentication
  slug: everysim-inc-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: EverySim Domain Security
  slug: everysim-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: everysim-inc
tags:
- Company
- Authentication
- OAuth
- SSO
- Identity
website: https://everysim.io
---
