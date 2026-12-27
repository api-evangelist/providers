---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/altitude-software/security/altitude-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altitude-software-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://altitudeapac.com/feed/
- group: company
  title: Altitude Software (APAC regional site, Enghouse Interactive)
  type: Website
  url: https://altitudeapac.com/
- group: operate
  title: Contact / Support
  type: Support
  url: https://altitudeapac.com/contact/
- group: company
  title: Resources — Articles & Insights
  type: Blog
  url: https://altitudeapac.com/resources/
- group: other
  title: Insight Partners portfolio profile
  type: Investment
  url: https://www.insightpartners.com/portfolio/altitude-software/
created: '2026-07-17'
description: 'Altitude Software is a contact center and unified customer interaction (uCI) software company founded in 1993 and headquartered in Lisbon, Portugal. Its flagship Altitude uCI suite provides omnichannel contact center capabilities — inbound/outbound campaigns, IVR and self-service, routing, dialer, recording and quality management, and CRM/ERP integration — with the Altitude uAgent SDK exposing Java, C/C++, .NET, SOAP, XML-RPC and web-service APIs for on-premises and cloud deployments. Altitude Software was a portfolio company of Insight Partners and was acquired by Enghouse Systems (TSX: ENGH) on 2020-12-30; the product line is now developed and maintained by Enghouse Interactive, and the brand continues to operate regionally (e.g. Altitude Software APAC). The company does not publish a modern public REST API, developer portal, or OpenAPI specification; integration is delivered through the proprietary uAgent SDK and packaged CRM/ERP connectors.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altitude-software.png
layout: provider
modified: '2026-10-06'
name: Altitude Software
nav: Providers
network: true
overview: 'Altitude Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contact Center, Customer Interaction Management, Call Center Software, and Customer Experience.


  Altitude Software''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altitude-software/altitude-software-2026-07-25T195834.png
security:
- kind: domain-security
  name: Altitude Software Domain Security
  slug: altitude-software-domain-security
  summary_line: TLSv1.3 · DMARC
slug: altitude-software
tags:
- Company
- Contact Center
- Customer Interaction Management
- Call Center Software
- Customer Experience
- Omnichannel
- CRM
- CCaaS
website: https://altitudeapac.com/
---
