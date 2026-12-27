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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to the Tanaza Cloud dashboard data set across three documented API families — Network Management, Network Monitoring, and Application — plus Push Contact Notifications webhooks. Re
  name: Tanaza Cloud API
  slug: tanaza-cloud-api
artifact_total: 3
asyncapis:
- description: ''
  name: Tanaza Push Notifications Webhooks
  slug: tanaza-push-notifications-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.tanaza.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.tanaza.com/
- group: docs
  title: ''
  type: Documentation
  url: https://success.tanaza.com/s/article/Tanaza-APIs-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://success.tanaza.com/s/article/Network-Status-APIs
- group: operate
  title: ''
  type: Support
  url: https://support.tanaza.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tanaza.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tanaza.com/tanaza-pricing-plans/
- group: start
  title: ''
  type: SignUp
  url: https://app.tanaza.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tanaza.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tanaza.com/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tanaza
- group: design
  href: https://artifacts.apis.io/tanaza/asyncapi/tanaza-push-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tanaza-push-notifications-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/tanaza/security/tanaza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tanaza-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tanaza/llms/tanaza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tanaza-llms.txt
- group: other
  href: https://artifacts.apis.io/tanaza/privacy/tanaza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tanaza-privacy-policy.yml
created: '2026-07-17'
description: Tanaza is a hardware-agnostic, cloud-based Wi-Fi management platform, headquartered in Milan, Italy, that lets managed service providers, system integrators, and businesses configure, monitor, and operate Wi-Fi access points, SSIDs, and networks from a single dashboard. Alongside its cloud management platform, Tanaza operates Classic Hotspot, a guest-Wi-Fi / captive-portal product with social login, paid Wi-Fi vouchers, splash-page editing, and analytics. Tanaza exposes three API families — a Network Management API, a Network Monitoring API, and an Application API — that give developers programmatic access to the Tanaza Cloud dashboard data set (networks, access points, MAC addresses, active SSIDs, connected clients, and signal strength in dBm), plus a Push Contact Notifications webhook feature that delivers event notifications to a customer-hosted endpoint over HTTP POST.
image: https://www.tanaza.com/wp-content/uploads/2020/03/hito-tanaza-logo.png
layout: provider
modified: '2026-07-21'
name: Tanaza
nav: Providers
network: true
overview: 'Tanaza is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wi-Fi, Networking, Cloud Management, and Access Points.


  The Tanaza catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tanaza''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 20.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 10.5
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 17.9
  provenance: null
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
screenshot: https://apis.io/screenshots/tanaza/tanaza-2026-09-02T162518.png
security:
- kind: domain-security
  name: Tanaza Domain Security
  slug: tanaza-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tanaza
tags:
- Company
- Wi-Fi
- Networking
- Cloud Management
- Access Points
- Hotspot
- Captive Portal
- Monitoring
- Managed Service Providers
- Telecommunications
website: https://www.tanaza.com/
---
