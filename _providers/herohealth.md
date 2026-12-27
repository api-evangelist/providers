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
- description: API for Herohealth smart medication management platform
  name: Herohealth API
  slug: herohealth-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/herohealth/llms/herohealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herohealth-llms.txt
- group: auth
  href: https://artifacts.apis.io/herohealth/well-known/herohealth-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/herohealth-support-security.txt
- group: agent
  href: https://artifacts.apis.io/herohealth/well-known/herohealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/herohealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/herohealth/hosts/herohealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/herohealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/herohealth/vendors/herohealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/herohealth-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.herohealth.com/
- group: auth
  href: https://artifacts.apis.io/herohealth/security/herohealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herohealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://herohealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://herohealth.com/our-product/
- group: docs
  title: ''
  type: APIReference
  url: https://herohealth.com/our-product/
- group: start
  title: ''
  type: GettingStarted
  url: https://herohealth.com/add-to-cart/
- group: operate
  title: ''
  type: Support
  url: https://support.herohealth.com/en/
- group: company
  title: ''
  type: Blog
  url: https://herohealth.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://herohealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herohealth.com/privacy/
coverage:
  checked: '2026-12-03'
  detail: Documentation page provides HTML only with no OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://herohealth.com/our-product/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HeroHealth provides a smart medication management platform that includes a countertop smart dispenser and a mobile app. The system helps individuals and caregivers track complex medication regimens, offers one‑button dispensing, alerts for missed doses, and secure access controls. HeroHealth aims to simplify pill management, reduce errors, and give peace of mind to families dealing with chronic conditions.
image: https://img.herohealth.com/storefront/hero-banner-with-text.png
layout: provider
modified: '2026-12-03'
name: Herohealth
nav: Providers
network: true
overview: 'Herohealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Medication Management, Smart Dispenser, and Mobile App.


  Herohealth''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.12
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herohealth/herohealth-2026-12-08T214444.png
security:
- kind: domain-security
  name: Herohealth Domain Security
  slug: herohealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herohealth
tags:
- Company
- Health Tech
- Medication Management
- Smart Dispenser
- Mobile App
website: https://herohealth.com
---
