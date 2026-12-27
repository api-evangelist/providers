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
- description: SandeshTech provides a CPaaS API for SMS, RCS, WhatsApp, Email, Voice and Chatbot solutions.
  name: SandeshTech CPaaS API
  slug: sandeshtech-cpaas-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/sandeshtech-com/conformance/sandeshtech-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sandeshtech-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/sandeshtech-com/hosts/sandeshtech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sandeshtech-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sandeshtech-com/security/sandeshtech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandeshtech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandeshtech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sandeshtech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sandeshtech.com/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://sandeshtech.com/blog
coverage:
  checked: '2026-11-22'
  detail: Provider documentation is HTML pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://sandeshtech.com/a2p-sms
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: SandeshTech Platforms Pvt. Ltd. provides a Communications Platform as a Service (CPaaS) enabling businesses in India to integrate SMS, RCS, WhatsApp, Email, Voice, and Chatbot solutions. Their platform offers secure OTP delivery, targeted marketing campaigns, and comprehensive analytics for customer engagement. Over 1800 enterprises use SandeshTech for transactional notifications, promotional messaging, and omnichannel communication, supported by features like link‑tracking, campaign analytics, and multi‑channel routing.
image: https://sandeshtech.com/img/og-image.jpg
layout: provider
modified: '2026-11-22'
name: SandeshTech Platforms Pvt. Ltd.
nav: Providers
network: true
overview: 'SandeshTech Platforms Pvt. Ltd. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CPaaS, Messaging, Business Communication, India, and Software-as-a-Service.


  SandeshTech Platforms Pvt. Ltd.''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    base: 11.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SandeshTech Platforms Pvt. Ltd. Domain Security
  slug: sandeshtech-com-domain-security
  summary_line: TLSv1.3
slug: sandeshtech-com
tags:
- CPaaS
- Messaging
- Business Communication
- India
- Software-as-a-Service
- Company
website: https://sandeshtech.com/
---
