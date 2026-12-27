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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/drinklmnt/well-known/drinklmnt-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/drinklmnt-help-security.txt
- group: agent
  href: https://artifacts.apis.io/drinklmnt/well-known/drinklmnt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drinklmnt-well-known.yml
- group: other
  href: https://artifacts.apis.io/drinklmnt/hosts/drinklmnt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drinklmnt-hosts.yml
- group: other
  href: https://artifacts.apis.io/drinklmnt/vendors/drinklmnt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drinklmnt-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.drinklmnt.com/
- group: auth
  href: https://artifacts.apis.io/drinklmnt/security/drinklmnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drinklmnt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinklmnt.com
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://drinklmnt.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinklmnt.com/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.drinklmnt.com/en-US
coverage:
  checked: '2026-11-30'
  detail: Help site renders JavaScript and returns no machine‑readable OpenAPI spec (404 on /openapi.json).
  evidence:
  - status: 404
    url: https://help.drinklmnt.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Drink LMNT, Inc. provides zero‑sugar electrolyte drink mixes designed for paleo‑keto and active lifestyles. Their products, such as LMNT Insider Bundle and flavored sparkling drinks, aim to restore health through proper hydration and electrolyte balance. The company emphasizes scientific formulation, vegan‑friendly ingredients, and offers extensive resources on electrolytes, hydration science, and product usage across their website.
layout: provider
modified: '2026-11-30'
name: Drink LMNT, INC.
nav: Providers
network: true
overview: 'Drink LMNT, INC. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electrolytes, Hydration, Health, Paleo, and Keto.


  Drink LMNT, INC.''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Drink LMNT, INC. Domain Security
  slug: drinklmnt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: drinklmnt
tags:
- Electrolytes
- Hydration
- Health
- Paleo
- Keto
- Vegan
website: https://drinklmnt.com
---
