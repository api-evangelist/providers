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
  type: Blog
  url: https://gms.net/news
- group: company
  title: ''
  type: BlogRSS
  url: https://gms.net/news/rss.xml
- group: other
  href: https://artifacts.apis.io/gms/hosts/gms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gms-hosts.yml
- group: other
  href: https://artifacts.apis.io/gms/vendors/gms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gms-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gms/security/gms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gms.net/
coverage:
  checked: '2026-10-03'
  detail: The provider's API endpoint https://gms.com/api returns a 404 page, with no OpenAPI or other machine-readable contract.
  evidence:
  - status: 404
    url: https://gms.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: GMS (Global Message Services) provides a multichannel communication platform offering CPaaS, email, SMS, WhatsApp, Viber, and chatbot solutions. Their APIs enable enterprises to integrate messaging, voice, and AI-driven interactions across channels, with robust security, analytics, and scalability for global outreach.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gms.png
layout: provider
modified: '2026-10-06'
name: GMS
nav: Providers
network: true
overview: 'GMS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, CPaaS, Messaging, Email, and Chatbots.


  GMS''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 4.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gms/gms-2026-10-11T104939.png
security:
- kind: domain-security
  name: GMS Domain Security
  slug: gms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gms
tags:
- Communications
- CPaaS
- Messaging
- Email
- Chatbots
website: https://gms.net/
---
