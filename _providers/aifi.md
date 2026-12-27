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
- group: auth
  href: https://artifacts.apis.io/aifi/security/aifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aifi.com/
- group: company
  title: ''
  type: About
  url: https://www.aifi.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.aifi.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.aifi.com/press-coverage
- group: company
  title: ''
  type: Partners
  url: https://www.aifi.com/partners
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aifi.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.aifi.com/lets-talk
- group: other
  title: ''
  type: OpenSourcePolicy
  url: https://www.aifi.com/open-source
- group: agent
  href: https://artifacts.apis.io/aifi/llms/aifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aifi-llms.txt
- group: agent
  href: https://artifacts.apis.io/aifi/well-known/aifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aifi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aifi/authentication/aifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aifi-authentication.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.aifi.com/realms/aifi/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/aifi/scopes/aifi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aifi-scopes.yml
- group: design
  href: https://artifacts.apis.io/aifi/conformance/aifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aifi-conformance.yml
- group: other
  href: https://artifacts.apis.io/aifi/privacy/aifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aifi-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: AiFi markets a suite of OASIS retailer APIs, but docs.aifi.com sits behind an oauth2-proxy that 302s every single path — including /openapi.json and every /.well-known/ path — to an AiFi Keycloak login (realm `aifi`, client_id `docs-oidc-client`), and www.aifi.com carries no developer, docs or API page at all, so not one line of the API reference or contract is publicly readable.
  evidence:
  - status: 302
    url: https://docs.aifi.com/openapi.json
  - status: 302
    url: https://docs.aifi.com/
  - status: 404
    url: https://www.aifi.com/developers
  - status: 404
    url: https://www.aifi.com/openapi.json
  - status: 200
    url: https://auth.aifi.com/realms/aifi/.well-known/openid-configuration
  reason: partner-login
  state: gated
created: '2026-08-06'
description: AiFi is a spatial-intelligence platform that uses camera-only computer vision to understand human behavior in physical spaces. Founded in 2016 and headquartered in San Francisco, it powers autonomous checkout, frictionless identity and entry, real-time fraud prevention, historical journey analytics and an operational co-pilot across retail, stadiums and arenas, quick-service restaurants, travel hubs, healthcare, campuses and government border control. The platform needs no shelf sensors or RFID and tracks shoppers with anonymous skeletal keypoint detection rather than facial recognition by default. AiFi publishes a suite of retailer-facing OASIS APIs that bridge its platform to POS (NCR, Oracle, Square) and payment (Stripe, Adyen) systems, but the developer documentation is served only to authenticated accounts through an AiFi Keycloak single sign-on.
image: https://framerusercontent.com/assets/5f5E5VdygR6bvI2EpHrCRo6Euo.png
layout: provider
modified: '2026-08-06'
name: AiFi
nav: Providers
network: true
overview: 'AiFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Computer Vision, Retail, Autonomous Checkout, and Spatial Intelligence.


  AiFi''s developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 9
scopes:
- name: AiFi Scopes
  scope_count: 10
  slug: aifi-scopes
  summary_line: 10 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 19.5
      score: 22.7
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aifi/aifi-2026-08-07T161053.png
security:
- kind: authentication
  name: AiFi Authentication
  slug: aifi-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: AiFi Domain Security
  slug: aifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aifi
tags:
- Company
- Computer Vision
- Retail
- Autonomous Checkout
- Spatial Intelligence
- Artificial Intelligence
- Analytics
- Identity
- Fraud Prevention
- Point-of-Sale
website: https://www.aifi.com/
---
