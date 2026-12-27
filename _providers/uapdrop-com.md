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
  href: https://artifacts.apis.io/uapdrop-com/plans/uapdrop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uapdrop-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/uapdrop-com/hosts/uapdrop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uapdrop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uapdrop-com/vendors/uapdrop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uapdrop-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uapdrop-com/security/uapdrop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uapdrop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uapdrop.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.uapdrop.com/api.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uapdrop.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uapdrop.com/terms.html
- group: operate
  title: ''
  type: Contact
  url: https://www.uapdrop.com/contact.html
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI or other machine-readable contract was found on the provider's website or API host.
  evidence:
  - status: 404
    url: https://www.uapdrop.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UAPDrop is a platform that aggregates live radio streams from around the world, offering users free access to thousands of stations across 240 countries. It also curates commentary, news, and archival documents related to unidentified aerial phenomena (UAP) and disinformation, providing searchable databases, books, and community‑generated content. The service includes tools like Air Drift for internet radio and ChefNudge for recipe suggestions, all without requiring sign‑up or apps.
image: https://www.uapdrop.com/images/uap-drop-og.jpg
layout: provider
modified: '2026-11-27'
name: UAPDrop
nav: Providers
network: true
overview: 'UAPDrop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Radio, UAP, Community, and Open Source.


  UAPDrop''s developer surface includes API reference and 8 more developer resources.'
plans:
- name: UAPDrop Plans Pricing
  plan_count: 2
  slug: uapdrop-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UAPDrop Domain Security
  slug: uapdrop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uapdrop-com
tags:
- Data
- Radio
- UAP
- Community
- Open Source
website: https://uapdrop.com/
---
