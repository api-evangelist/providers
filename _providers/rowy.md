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
- baseURL: https://docs.rowy.io
  baseurl_source: spec
  description: Rowy's primary inbound API surface. Each table can generate an HTTPS webhook endpoint running on Google Cloud Run (the rowy-hooks service) that receives POST requests from external systems. Built-in t
  name: Rowy Webhooks
  slug: rowy-webhooks
- baseURL: https://docs.rowy.io
  baseurl_source: spec
  description: Rowy Run is a group of Google Cloud Run services (rowy-backend and rowy-hooks) deployed into the user's own GCP project that powers derivatives, action scripts, webhooks, user management, and one-clic
  name: Rowy Run / Cloud Functions
  slug: rowy-run-cloud-functions
- baseURL: https://docs.rowy.io
  baseurl_source: spec
  description: Rowy tables map directly onto Google Cloud Firestore collections. Programmatic data access is not a Rowy-specific REST API; it is the underlying Firestore data store reached via the Firebase/Google Cl
  name: Rowy Firestore Data
  slug: rowy-firestore-data
artifact_total: 8
collections:
- collection_type: open
  name: Rowy
  slug: open-rowy
common:
- group: company
  title: ''
  type: Blog
  url: https://www.rowy.io/blog
- group: auth
  href: https://artifacts.apis.io/rowy/security/rowy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rowyio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rowyio
- group: company
  title: ''
  type: Website
  url: https://www.rowy.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rowy.io
- group: commercial
  href: https://artifacts.apis.io/rowy/plans/rowy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rowy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rowy/rate-limits/rowy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rowy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rowy/finops/rowy-finops.yml
  title: ''
  type: FinOps
  url: finops/rowy-finops.yml
created: '2026-06-20'
description: Rowy is an open-source low-code backend platform that puts an Airtable-like spreadsheet UI on top of Google Cloud Firestore, with JavaScript/TypeScript Cloud Functions, column automations, and webhooks. It is primarily a UI plus a Firebase/GCP framework deployed into the user's own project; its main inbound API surface is per-table webhooks running on Cloud Run, alongside Rowy Run backend services and the underlying Firestore data store accessed via the Firebase SDK.
finops:
- has_sources: true
  method: generated
  name: Rowy Finops
  primary_unit: ''
  service_category: Developer Tools and Low-Code
  slug: rowy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rowy.png
layout: provider
modified: '2026-10-06'
name: Rowy
nav: Providers
network: true
overview: 'Rowy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Webhooks, Run / Cloud Functions, and Firestore Data. Tagged areas include Low-Code, Backend, Firestore, Firebase, and Webhook.


  Rowy''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Rowy Plans Pricing
  plan_count: 3
  slug: rowy-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Rowy Rate Limits
  slug: rowy-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rowy/rowy-2026-06-20T193228.png
security:
- kind: domain-security
  name: Rowy Domain Security
  slug: rowy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rowy
tags:
- Low-Code
- Backend
- Firestore
- Firebase
- Webhook
- Cloud Functions
website: https://www.rowy.io
---
