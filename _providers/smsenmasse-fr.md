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
api_count: 1
apis:
- description: Bulk SMS messaging API documented on the provider's website, but no machine‑readable contract was found.
  name: SMS en Masse API
  slug: sms-en-masse-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/smsenmasse-fr/hosts/smsenmasse-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smsenmasse-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/smsenmasse-fr/vendors/smsenmasse-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smsenmasse-fr-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.smsenmasse.fr/v1/public/login/
- group: auth
  href: https://artifacts.apis.io/smsenmasse-fr/security/smsenmasse-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsenmasse-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smsenmasse.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.smsenmasse.fr/api-connecteurs/
- group: company
  title: ''
  type: Blog
  url: https://www.smsenmasse.fr/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smsenmasse.fr/tarif/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smsenmasse.fr/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smsenmasse.fr/confidentialite/
coverage:
  checked: '2026-11-25'
  detail: Provider's documentation page lists an API but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available.
  evidence:
  - status: 200
    url: https://www.smsenmasse.fr/api-connecteurs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SMS en Masse provides a French-based platform for bulk SMS marketing, enabling businesses to send campaigns, alerts, and promotional messages quickly and affordably. Hosted in France with full GDPR compliance, the service offers a user-friendly interface, no subscription fees, and pay‑per‑SMS pricing, targeting e‑commerce, education, healthcare, local authorities, and independent professionals.
layout: provider
modified: '2026-11-24'
name: SMS en Masse
nav: Providers
network: true
overview: 'SMS en Masse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, Communications, Bulk Messaging, and France.


  SMS en Masse''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMS en Masse Domain Security
  slug: smsenmasse-fr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: smsenmasse-fr
tags:
- SMS
- Marketing
- Communications
- Bulk Messaging
- France
website: https://smsenmasse.fr/
---
