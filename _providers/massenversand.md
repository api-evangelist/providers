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
- group: agent
  href: https://artifacts.apis.io/massenversand/llms/massenversand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/massenversand-llms.txt
- group: other
  href: https://artifacts.apis.io/massenversand/hosts/massenversand-hosts.yml
  title: ''
  type: Hosts
  url: hosts/massenversand-hosts.yml
- group: other
  href: https://artifacts.apis.io/massenversand/vendors/massenversand-vendors.yml
  title: ''
  type: Vendors
  url: vendors/massenversand-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.massenversand.de/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.massenversand.de/
- group: start
  title: ''
  type: Login
  url: https://www.massenversand.de/login/
- group: auth
  href: https://artifacts.apis.io/massenversand/security/massenversand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/massenversand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.massenversand.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.massenversand.de/sms-api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.massenversand.de/sms-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.massenversand.de/testen/
- group: company
  title: ''
  type: Blog
  url: https://www.massenversand.de/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.massenversand.de/preise/
coverage:
  checked: '2026-10-26'
  detail: The provider's documentation page https://www.massenversand.de/sms-api/ returns HTML with no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.massenversand.de/sms-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Massenversand provides an online SMS gateway and messaging platform in Germany, offering SMS sending via API, email-to-SMS, and web interface. It supports bulk messaging, two‑factor authentication, appointment reminders, and marketing campaigns with features like scheduling, templates, and personalization. Users can test the service for free and integrate the SMS Gateway API quickly without additional software.
image: https://www.massenversand.de/wp-content/uploads/imagery-generic.png
layout: provider
modified: '2026-10-26'
name: Massenversand
nav: Providers
network: true
overview: 'Massenversand is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Messaging, Marketing, Germany, and Communications.


  Massenversand''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, and 7 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/massenversand/massenversand-2026-11-03T135346.png
security:
- kind: domain-security
  name: Massenversand Domain Security
  slug: massenversand-domain-security
  summary_line: TLSv1.3 · DMARC
slug: massenversand
tags:
- SMS
- Messaging
- Marketing
- Germany
- Communications
website: https://www.massenversand.de/
---
