---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Spectrum Enterprise Open API provides B2B REST API access for enterprise clients to integrate directly with the Spectrum Enterprise portal. It supports automated ticket creation and management, ci
  name: Spectrum Enterprise Client API
  slug: spectrum-enterprise-api
- description: The Spectrum Carrier Serviceability API enables carrier partners to submit address serviceability requests to determine Charter network coverage. Supports both single-address and batch address service
  name: Spectrum Carrier Serviceability API
  slug: carrier-serviceability-api
- description: Bryte IQ is Charter Communications' NaaS developer platform built on the Linux Foundation's CAMARA open API framework. Launched in September 2024, it provides secure, privacy-friendly APIs for third-p
  name: Bryte IQ Network-as-a-Service API
  slug: bryte-iq-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/charter/security/charter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spectrum.com
- group: company
  title: ''
  type: Website
  url: https://corporate.charter.com
- group: company
  title: ''
  type: EnterpriseWebsite
  url: https://enterprise.spectrum.com
- group: docs
  title: ''
  type: Documentation
  url: https://enterprise.spectrum.com/support/faqs/api-faqs.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/charter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charter-communications
- group: company
  title: ''
  type: Blog
  url: https://corporate.charter.com/newsroom
- group: commercial
  href: https://artifacts.apis.io/charter/plans/charter-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/charter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charter/rate-limits/charter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charter/finops/charter-finops.yml
  title: ''
  type: FinOps
  url: finops/charter-finops.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://statusgator.com/services/charter-communications
- group: other
  title: ''
  type: X
  url: https://x.com/CharterNewsroom
- group: commercial
  href: https://artifacts.apis.io/charter/plans/charter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charter-plans-pricing.yml
created: '2026-06-13'
description: Charter Communications, operating under the Spectrum brand, is the second-largest cable operator in the United States serving more than 32 million customers across 41 states. Charter offers REST APIs for enterprise network provisioning, service account management, broadband diagnostics, customer support ticket automation, and circuit serviceability. The Spectrum Enterprise Open API enables B2B integrations for ticketing, circuit management, and network operations. Charter's Bryte IQ platform, built on the Linux Foundation's CAMARA framework, provides NaaS (Network-as-a-Service) APIs enabling third-party developers to build services that interact with Charter's wired and wireless networks, including connected device visibility, CPE management, and home network support.
finops:
- has_sources: false
  method: generated
  name: Charter Communications Finops
  primary_unit: ''
  service_category: ''
  slug: charter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charter.png
layout: provider
modified: '2026-07-25'
name: Charter Communications
nav: Providers
network: true
overview: 'Charter Communications is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Internet Service Provider, Cable, Network Provisioning, and Broadband.


  Charter Communications'' developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Charter Communications Plans Pricing
  plan_count: 3
  slug: charter-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Charter Communications Rate Limits
  slug: charter-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 20.4
      score: 3.5
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 3.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charter/charter-2026-06-20T174232.png
security:
- kind: domain-security
  name: Charter Communications Domain Security
  slug: charter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: charter
tags:
- Telecommunications
- Internet Service Provider
- Cable
- Network Provisioning
- Broadband
- Spectrum
- NaaS
- Enterprise
website: https://www.spectrum.com
---
