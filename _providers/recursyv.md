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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/recursyv/plans/recursyv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recursyv-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/recursyv/hosts/recursyv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recursyv-hosts.yml
- group: auth
  href: https://artifacts.apis.io/recursyv/security/recursyv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recursyv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.recursyv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.recursyv.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.recursyv.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recursyv.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.recursyv.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.recursyv.com/insights/
- group: other
  href: https://artifacts.apis.io/recursyv/privacy/recursyv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recursyv-privacy-policy.yml
coverage:
  checked: '2026-10-21'
  detail: Docs at https://www.recursyv.com/ return HTML shells for OpenAPI endpoints, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://www.recursyv.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Recursyv provides enterprise integration and AI solutions, connecting managed service providers (MSPs) with various SaaS platforms such as Autotask, ServiceNow, Jira, HubSpot, ConnectWise, HaloPSA, Freshservice, and CRM systems. Their platform offers ready‑made integrations, bespoke use cases, and managed integration services, supported by a support portal and pricing plans. Recursyv aims to streamline service‑desk to service‑desk workflows and deliver AI‑enhanced automation for B2B customers.
image: https://www.recursyv.com/assets/img/recursyv-logo.png
layout: provider
modified: '2026-10-21'
name: Recursyv
nav: Providers
network: true
overview: 'Recursyv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Managed Service, Artificial Intelligence, ITSM, and PSA.


  Recursyv''s developer surface includes documentation, pricing, support, engineering blog, and 6 more developer resources.'
plans:
- name: Recursyv Plans Pricing
  plan_count: 1
  slug: recursyv-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/recursyv/recursyv-2026-11-03T142058.png
security:
- kind: domain-security
  name: Recursyv Domain Security
  slug: recursyv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recursyv
tags:
- Integration
- Managed Service
- Artificial Intelligence
- ITSM
- PSA
- CRM
website: https://www.recursyv.com/
---
