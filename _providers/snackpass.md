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
- group: company
  title: ''
  type: Website
  url: https://web.snackpass.co
- group: operate
  title: ''
  type: Support
  url: https://support.snackpass.co/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.snackpass.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.snackpass.co/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.snackpass.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snackpass
- group: auth
  href: https://artifacts.apis.io/snackpass/security/snackpass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snackpass-domain-security.yml
- group: other
  href: https://artifacts.apis.io/snackpass/privacy/snackpass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snackpass-privacy-policy.yml
created: '2026-07-17'
description: 'Snackpass is an all-in-one marketing, point-of-sale (POS), and payments platform built for quick-service and fast-casual restaurants. It unifies front-of-house and back-of-house operations in one system: cloud POS, integrated card and mobile payments, self-serve kiosks, online and QR/table ordering, a consumer mobile app, kitchen display systems, loyalty and rewards, SMS/marketing automation, and commission-free delivery. Snackpass serves thousands of restaurants from independent boba and coffee shops to national franchises and has facilitated tens of millions of guest transactions. The company is privately held and backed by a16z, Craft Ventures, and General Catalyst. Snackpass does not publish a public developer API, OpenAPI specification, SDKs, or a developer portal; third-party ordering and delivery integrations (Uber Eats, DoorDash, GrubHub) are brokered through partners such as Deliverect and GetOrder rather than a documented public API surface.'
image: https://framerusercontent.com/assets/7npqYShq5M14s2NBZjj8aYEWA.png
layout: provider
modified: '2026-07-21'
name: Snackpass
nav: Providers
network: true
overview: 'Snackpass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Point-of-Sale, Payments, and Food Ordering.


  Snackpass'' developer surface includes support, signup flow, and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 19.5
      score: 4.7
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snackpass/snackpass-2026-09-02T160027.png
security:
- kind: domain-security
  name: Snackpass Domain Security
  slug: snackpass-domain-security
  summary_line: DMARC
slug: snackpass
tags:
- Company
- Restaurant
- Point-of-Sale
- Payments
- Food Ordering
- Loyalty
- Marketing
- Kiosk
- Hospitality
website: https://web.snackpass.co
---
