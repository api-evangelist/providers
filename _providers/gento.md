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
- description: Gento provides a healthcare staffing marketplace platform.
  name: Gento API
  slug: gento-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gento/hosts/gento-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gento-hosts.yml
- group: other
  href: https://artifacts.apis.io/gento/vendors/gento-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gento-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gento.io/
- group: auth
  href: https://artifacts.apis.io/gento/security/gento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gento.io/
coverage:
  checked: '2026-12-02'
  detail: Provider's developer portal at https://dev.gento.io/ loads a JavaScript single-page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.gento.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gento is an online healthcare staffing marketplace that connects clinicians, such as nurses, therapists, and aides, with healthcare providers and agencies for per‑diem and full‑time in‑home care assignments. The platform offers a digital marketplace to streamline hiring, scheduling, and care delivery, aiming to reimagine the way health services are staffed and managed across the United States.
image: http://www.gento.io/wp-content/uploads/2019/10/logo_icon.png
layout: provider
modified: '2026-12-02'
name: Gento
nav: Providers
network: true
overview: 'Gento is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Staffing, Marketplace, Nurses, and Therapists.


  Gento''s developer surface includes documentation and 4 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gento/gento-2026-12-08T211731.png
security:
- kind: domain-security
  name: Gento Domain Security
  slug: gento-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gento
tags:
- Healthcare
- Staffing
- Marketplace
- Nurses
- Therapists
website: https://www.gento.io/
---
