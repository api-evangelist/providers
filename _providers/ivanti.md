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
    markdown_negotiation: true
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: REST APIs for the Ivanti Neurons platform covering inventory, patch management, and bots.
  name: Ivanti Neurons for People and Devices
  slug: neurons-people-devices
- description: REST API for Ivanti Neurons for MDM, providing programmatic access to mobile device management capabilities.
  name: Ivanti Neurons for MDM
  slug: neurons-mdm
- description: REST API for Ivanti Neurons for ITSM, exposing IT service management data and operations.
  name: Ivanti Neurons for ITSM
  slug: neurons-itsm
- description: REST API for Ivanti Neurons for Zero-Trust Access, providing programmatic configuration of zero-trust policies.
  name: Ivanti Neurons for Zero-Trust Access
  slug: neurons-zta
- description: Patch and software distribution APIs for Ivanti Endpoint Manager (EPM).
  name: Ivanti Endpoint Manager
  slug: endpoint-manager
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/ivanti/plans/ivanti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ivanti-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ivanti/rate-limits/ivanti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ivanti-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ivanti/finops/ivanti-finops.yml
  title: ''
  type: FinOps
  url: finops/ivanti-finops.yml
- group: auth
  href: https://artifacts.apis.io/ivanti/security/ivanti-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ivanti-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ivanti/security/ivanti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivanti-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ivanti
- group: company
  title: ''
  type: Website
  url: https://www.ivanti.com
- group: operate
  title: ''
  type: API Support
  url: https://www.ivanti.com/support/api
- group: other
  title: ''
  type: Resources
  url: https://www.ivanti.com/resources
- group: build
  title: ''
  type: Integrations
  url: https://www.ivanti.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.ivanti.com/blog/rss
created: '2026-03-27'
description: Ivanti is an IT asset management and security platform providing unified endpoint management, patch management, and IT service management. The Ivanti Neurons product family exposes REST APIs across People & Devices, MDM, ITSM, and Zero-Trust Access, alongside Endpoint Manager APIs for patch and software distribution.
finops:
- has_sources: false
  method: generated
  name: Ivanti Finops
  primary_unit: request
  service_category: API
  slug: ivanti-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ivanti.png
layout: provider
modified: '2026-04-28'
name: Ivanti
nav: Providers
network: true
overview: 'Ivanti is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Endpoint Management, IT Asset Management, ITSM, Patch Management, and Mobile Device Management.


  Ivanti''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: Ivanti Plans Pricing
  plan_count: 3
  slug: ivanti-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Ivanti Rate Limits
  slug: ivanti-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 16.7
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ivanti/ivanti-2026-06-20T183639.png
security:
- kind: domain-security
  name: Ivanti Domain Security
  slug: ivanti-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ivanti Vulnerability Disclosure
  slug: ivanti-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ivanti
tags:
- Endpoint Management
- IT Asset Management
- ITSM
- Patch Management
- Mobile Device Management
- Zero Trust
website: https://www.ivanti.com
---
