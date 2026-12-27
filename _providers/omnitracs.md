---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 3
apis:
- description: Integration web services for the Omnitracs Roadnet routing and dispatch platform (route planning and optimization, orders/stops, and schedules). A live Swagger UI is published at the integration host,
  name: Omnitracs Web Services (Roadnet Platform)
  provenance: modeled
  slug: omnitracs-web-services-api
- description: 'Services Portal entity-management web services for maintaining fleet master data - vehicle maintenance (add/edit), driver maintenance (add/edit), and trailer management, with HOS Group membership and '
  name: Omnitracs Entity Management Web Services
  provenance: modeled
  slug: omnitracs-entity-management-api
- description: A publish-subscribe integration service in which Omnitracs applications continually publish transactions (vehicle positions/GPS, driver messages, Hours-of-Service logs, and critical-event / driver-coa
  name: Omnitracs Event Subscription Service (ESS)
  provenance: modeled
  slug: omnitracs-event-subscription-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/omnitracs/security/omnitracs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnitracs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/omnitracs
- group: company
  title: ''
  type: Website
  url: https://www.omnitracs.com
- group: docs
  title: ''
  type: Documentation
  url: https://apex-prod-integration.aws.roadnet.com/integration/api-docs/index.html
- group: start
  title: ''
  type: SignupURL
  url: https://services.omnitracs.com/portalWeb/
- group: commercial
  href: https://artifacts.apis.io/omnitracs/plans/omnitracs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omnitracs-plans-pricing.yml
- group: other
  title: ''
  type: Parent
  url: https://www.solera.com/solutions/fleet-solutions/omnitracs/
created: '2026-07-04'
description: Omnitracs is a commercial fleet management, telematics, and transportation-management provider, now part of Solera Inc. (acquired 2021, operating under Solera Fleet Solutions). Its Omnitracs One platform and the Omnitracs Roadnet routing platform serve roughly 15,000 fleet customers with ELD / Hours-of-Service compliance, telematics and GPS positioning, driver workflow and messaging, routing and dispatch, and video safety. Omnitracs exposes real integration APIs and web services (Roadnet Web Services, the Services Portal Entity Management web services, and the SOAP/XML Event Subscription Service that streams positions, messages, HOS, and critical events), but access is partner- and customer-account gated - there is no open, self-service public developer portal. API credentials (a username/password with API access) and the integration developer wiki are provisioned to contracted customers and integration partners. Endpoints documented here for gated surfaces are honestly modeled
  from public integration notes, not from an open reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnitracs.png
layout: provider
modified: '2026-07-04'
name: Omnitracs
nav: Providers
network: true
overview: 'Omnitracs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, ELD, Hours of Service, and Transportation.


  Omnitracs'' developer surface includes documentation and 6 more developer resources.'
plans:
- name: Omnitracs Plans Pricing
  plan_count: 3
  slug: omnitracs-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnitracs/omnitracs-2026-08-07T190158.png
security:
- kind: domain-security
  name: Omnitracs Domain Security
  slug: omnitracs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omnitracs
tags:
- Fleet Management
- Telematics
- ELD
- Hours of Service
- Transportation
- Routing
- Trucking
- GPS
- Solera
website: https://www.omnitracs.com
---
