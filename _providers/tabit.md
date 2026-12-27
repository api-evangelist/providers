---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Order capture and management across Tabit's mobile POS (PAD), online ordering (Order), kiosk, and delivery (Wheels) products. Order data flows to third-party channels (e.g., DoorDash Marketplace) thro
  name: Tabit Orders API
  slug: tabit-orders-api
- description: Menu and item/modifier management used to publish Tabit menus to online-ordering and third-party delivery channels (third-party menu management). Exposed to partners through Tabit's integration progra
  name: Tabit Menu API
  slug: tabit-menu-api
- description: Reservation and guest-management capabilities, including integration with reservation software (e.g., Tabit is a listed OpenTable POS integration partner). Reservation data exchange is handled via cer
  name: Tabit Reservations API
  slug: tabit-reservations-api
- description: Tabit Pay handles tableside card, tap-to-pay, and pay-at-table flows (QR / SMS to the guest's device) along with a Secure Payment Form (SPF) component maintained by Tabit's engineering org. Payment pr
  name: Tabit Payments API
  slug: tabit-payments-api
- description: Tabit's partner integration surface spanning Hotel PMS, white-label delivery (e.g., DoorDash Marketplace), analytics, reservation software, and front/back-of-house software. Onboarding is driven by an
  name: Tabit Integrations API
  slug: tabit-integrations-api
artifact_total: 10
collections:
- collection_type: open
  name: Tabit API
  slug: open-tabit
common:
- group: auth
  href: https://artifacts.apis.io/tabit/security/tabit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabit-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inPact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tabit-technologies
- group: company
  title: ''
  type: Website
  url: https://www.tabit.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://support-us.tabit.cloud/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/tabit/plans/tabit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tabit/rate-limits/tabit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tabit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tabit/finops/tabit-finops.yml
  title: ''
  type: FinOps
  url: finops/tabit-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tabit.cloud/blog/feed/
created: '2026-06-21'
description: Tabit is a mobile-first, cloud-based restaurant point-of-sale and hospitality management platform from Tabit Technologies. Its product suite spans tableside mobile ordering and payments (PAD/Pay), online ordering (Order), kitchen display (Chef), self-service kiosks, delivery (Wheels), guest management, gift cards, and hotel F&B/PMS integration. Tabit does not publish a public, self-service developer API or API reference; integrations are delivered through a partner program and an integration-request process rather than an open developer portal.
finops:
- has_sources: true
  method: generated
  name: Tabit Finops
  primary_unit: ''
  service_category: Software
  slug: tabit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tabit.png
layout: provider
modified: '2026-06-21'
name: Tabit
nav: Providers
network: true
overview: 'Tabit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Orders API, Menu API, Reservations API, and 2 more. Tagged areas include Restaurant, Point-of-Sale, Hospitality, Ordering, and Payments.


  Tabit''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Tabit Plans Pricing
  plan_count: 1
  slug: tabit-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Tabit Rate Limits
  slug: tabit-rate-limits
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 18.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tabit/tabit-2026-09-02T161703.png
security:
- kind: domain-security
  name: Tabit Domain Security
  slug: tabit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tabit
tags:
- Restaurant
- Point-of-Sale
- Hospitality
- Ordering
- Payments
website: https://www.tabit.cloud/
---
