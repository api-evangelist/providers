---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: The Ensign Group API provides access to platform services and data for enterprise integration and automation.
  name: Ensign Group API
  slug: ensign-group-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/ensign-group/hosts/ensign-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ensign-group-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ensigngroup.net/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/ensign-group/plans/ensign-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ensign-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ensign-group/rate-limits/ensign-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ensign-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ensign-group/finops/ensign-group-finops.yml
  title: ''
  type: FinOps
  url: finops/ensign-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/ensign-group/security/ensign-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensign-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ensign-group-inc-the
- group: company
  title: ''
  type: Website
  url: https://www.ensigngroup.net
- group: company
  title: ''
  type: Blog
  url: https://www.ensigngroup.net/feed/
coverage:
  checked: '2026-12-06'
  detail: All probes of typical OpenAPI endpoints on api.ensigngroup.net, developer.ensigngroup.net, www.ensigngroup.net, ensigngroup.net, and investor.ensigngroup.net returned no spec and the site lacks a developer portal.
  evidence:
  - status: 0
    url: https://api.ensigngroup.net/openapi.json
  - status: 0
    url: https://developer.ensigngroup.net/openapi.json
  - status: 301
    url: https://www.ensigngroup.net/openapi.json
  - status: 404
    url: https://ensigngroup.net/openapi.json
  - status: 403
    url: https://investor.ensigngroup.net/openapi.json
  reason: no-developer-program
  state: none
created: '2026-04-19'
description: The Ensign Group, Inc. is a leading senior‑living and post‑acute care provider operating a network of skilled nursing, rehabilitation, and long‑term care facilities across the United States. Since its founding in 1999, the company has focused on delivering high‑quality, compassionate care while empowering local affiliate management teams to tailor services to community needs. The Ensign Group API offers programmatic access to platform services, resident data, care plans, and integration points for enterprise partners, enabling automation of workflows, reporting, and data exchange across its healthcare ecosystem.
finops:
- has_sources: true
  method: generated
  name: Ensign Group Finops
  primary_unit: ''
  service_category: Healthcare / Post-Acute Integration
  slug: ensign-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ensign-group.png
layout: provider
modified: '2026-04-19'
name: Ensign Group
nav: Providers
network: true
overview: 'Ensign Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Senior Living, Healthcare, Post-Acute, Skilled Nursing, and Rehabilitation Therapy.


  Ensign Group''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Ensign Group Plans Pricing
  plan_count: 1
  slug: ensign-group-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Ensign Group Rate Limits
  slug: ensign-group-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 12.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ensign-group/ensign-group-2026-06-20T180727.png
security:
- kind: domain-security
  name: Ensign Group Domain Security
  slug: ensign-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ensign-group
tags:
- Senior Living
- Healthcare
- Post-Acute
- Skilled Nursing
- Rehabilitation Therapy
- Assisted Living
- Post‑Acute Care
- Long‑Term Care - Senior Living - Healthcare - Post-Acute
website: https://www.ensigngroup.net
---
