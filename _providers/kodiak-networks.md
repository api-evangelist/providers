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
- group: auth
  href: https://artifacts.apis.io/kodiak-networks/security/kodiak-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodiak-networks-domain-security.yml
- group: company
  title: Kodiak Networks (legacy domain — maintenance placeholder)
  type: Website
  url: http://www.kodiaknetworks.com/
- group: other
  title: Motorola Solutions — Kodiak, Mission-Critical PTT for Carriers
  type: ProductPage
  url: https://www.motorolasolutions.com/en_us/products/command-center-software/broadband-ptt-and-lmr-interoperability/mcptt-deployment.html
- group: start
  title: Motorola Solutions Application Developer Program (gateway to Broadband Push-to-X APIs)
  type: DeveloperPortal
  url: https://www.motorolasolutions.com/en_us/developers/application-partner-developer-program.html
- group: start
  title: Motorola Solutions API partner onboarding application
  type: SignUp
  url: https://partnerapply.motorolasolutions.com/s/api-partner-onboarding-new-application?language=en_US
- group: agent
  href: https://artifacts.apis.io/kodiak-networks/llms/kodiak-networks-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/kodiak-networks-llms.txt
- group: auth
  href: https://artifacts.apis.io/kodiak-networks/security/kodiak-networks-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/kodiak-networks-domain-security.yml
created: '2026-07-17'
description: 'Kodiak Networks built a carrier-grade Push-to-Talk over Cellular (PoC) platform that wireless operators deployed as their own branded push-to-talk service, competing with legacy land mobile radio for dispatch, field-service and public-safety workforces. Motorola Solutions acquired the company in 2017 and the technology now ships as Motorola Solutions'' "Kodiak" mission-critical push-to-talk (MCPTT) offering for carriers, aligned to the 3GPP SA WG6 MCPTT specifications (TS 23.379, TS 24.382, TS 24.482, TS 22.582) and interoperable with land mobile radio through Critical Connect. Kodiak Networks no longer operates independently: its legacy domain serves only a static "Site under maintenance" placeholder over plain HTTP, and it publishes no OpenAPI, developer documentation, SDKs or public API surface of its own. Broadband push-to-talk APIs for third-party integration do exist, but access is gated behind the Motorola Solutions Application Developer Program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kodiak-networks.png
layout: provider
modified: '2026-07-19'
name: Kodiak Networks
nav: Providers
network: true
overview: 'Kodiak Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Push To Talk, Telecommunications, Mobile, and Public Safety.


  Kodiak Networks'' developer surface includes signup flow and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.0
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance: null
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
screenshot: https://apis.io/screenshots/kodiak-networks/kodiak-networks-2026-07-25T224051.png
security:
- kind: domain-security
  name: Kodiak Networks Domain Security
  slug: kodiak-networks-domain-security
  summary_line: DMARC
slug: kodiak-networks
tags:
- Company
- Push To Talk
- Telecommunications
- Mobile
- Public Safety
- Wireless Carriers
- MCPTT
- Acquired
website: http://www.kodiaknetworks.com/
---
