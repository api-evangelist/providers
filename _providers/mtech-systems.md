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
api_count: 1
apis:
- description: MTech Systems supply chain data management platform with AI and BI capabilities for poultry and animal protein producers.
  name: MTech Systems
  slug: mtech-systems
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/mtech-systems/hosts/mtech-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mtech-systems-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://mtechsystems.io/help-center/
- group: auth
  title: ''
  type: Security
  url: https://mtechsystems.io/p-2/swine/mtech-plus/se-deck/security/
- group: commercial
  href: https://artifacts.apis.io/mtech-systems/plans/mtech-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mtech-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mtech-systems/rate-limits/mtech-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mtech-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mtech-systems/finops/mtech-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/mtech-systems-finops.yml
- group: auth
  href: https://artifacts.apis.io/mtech-systems/security/mtech-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mtech-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mtech-systems/security/mtech-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtech-systems-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://mtechsystems.io/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mtechsystemshq
- group: company
  title: ''
  type: Website
  url: https://mtechsystems.io/
- group: operate
  title: ''
  type: Contact
  url: https://mtechsystems.io/contact/
- group: other
  href: https://artifacts.apis.io/mtech-systems/compliance/mtech-systems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mtech-systems-compliance.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mtechsystems.io/legal/privacy-policy/
created: '2025-02-24'
description: MTech Systems provides full supply chain data management with artificial intelligence and business intelligence functionality for poultry and animal protein producers, including the Amino, Sonar, Proline, and Axis products.
finops:
- has_sources: false
  method: generated
  name: MTech Systems Finops
  primary_unit: request
  service_category: API
  slug: mtech-systems-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mtech-systems.png
layout: provider
modified: '2026-04-28'
name: MTech Systems
nav: Providers
network: true
overview: 'MTech Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agriculture, Business Intelligence, Data Management, and Poultry.


  MTech Systems'' developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: MTech Systems Plans Pricing
  plan_count: 3
  slug: mtech-systems-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: MTech Systems Rate Limits
  slug: mtech-systems-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mtech-systems/mtech-systems-2026-06-20T185852.png
security:
- kind: domain-security
  name: MTech Systems Domain Security
  slug: mtech-systems-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: MTech Systems Trust Center
  slug: mtech-systems-trust-center
  summary_line: trust center published
slug: mtech-systems
tags:
- Artificial Intelligence
- Agriculture
- Business Intelligence
- Data Management
- Poultry
- Supply Chain
website: https://mtechsystems.io/
---
