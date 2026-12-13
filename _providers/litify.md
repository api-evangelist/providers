---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Provides access to the Litify legal operating system via the Salesforce REST API. Supports managing matters, intakes, documents, tasks, time tracking, billing, and client communications for law firms.
  name: Litify Salesforce REST API
  slug: litify-salesforce-rest-api
- description: Provides access to Litify's Docrio document management layer, enabling integrators to create, retrieve, and manage documents and folders associated with legal matters. Documents uploaded via integrati
  name: Litify Docrio API
  slug: litify-docrio-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/litify/security/litify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litify-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/litify/refs/heads/main/plans/litify-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/litify/refs/heads/main/rate-limits/litify-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/litify/refs/heads/main/finops/litify-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.litify.com/
- group: company
  title: ''
  type: Blog
  url: https://www.litify.com/blog
- group: commercial
  title: ''
  type: LegalTermsOfService
  url: https://www.litify.com/legal/litify-api-integration-agreement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.litify.com/pricing
created: '2026-06-13'
description: Litify is a legal operating system built on Salesforce that provides REST APIs for managing matters, intakes, documents, tasks, time tracking, billing, and client communications for law firms and legal departments. Integrators access Litify functionality via the Salesforce REST API and the Litify Docrio API under the terms of the Litify API Integration Agreement.
finops:
- has_sources: true
  method: generated
  name: Litify Finops
  primary_unit: ''
  service_category: ''
  slug: litify-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/litify.png
jsonld:
- class_count: 10
  name: Litify Context
  property_count: 9
  slug: litify-context
layout: provider
modified: '2026-06-13'
name: Litify
nav: Providers
network: true
overview: 'Litify is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Law Firms, Matter Management, Intake Management, and Document Management.


  The Litify catalog on APIs.io includes 1 JSON-LD context.


  Litify''s developer surface includes engineering blog, pricing, and 6 more developer resources.'
plans:
- name: Litify Plans Pricing
  plan_count: 2
  slug: litify-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Litify Rate Limits
  slug: litify-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/litify/litify-2026-06-20T184607.png
security:
- kind: domain-security
  name: Litify Domain Security
  slug: litify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: litify
tags:
- Legal
- Law Firms
- Matter Management
- Intake Management
- Document Management
- Time Tracking
- Billing
- Client Communications
- Legal Tech
- Salesforce
website: https://www.litify.com/
---
