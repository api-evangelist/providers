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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/telecom-argentina/well-known/telecom-argentina-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telecom-argentina-well-known.yml
- group: other
  href: https://artifacts.apis.io/telecom-argentina/hosts/telecom-argentina-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telecom-argentina-hosts.yml
- group: other
  href: https://artifacts.apis.io/telecom-argentina/vendors/telecom-argentina-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telecom-argentina-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.personal.com.ar/tech/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.personal.com.ar/content/dam/teco-cms-ecosystem/pdfs/tyc/tyc-generales/politica-de-privacidad-y-uso-de-datos-de-TELECOM.pdf
- group: auth
  href: https://artifacts.apis.io/telecom-argentina/security/telecom-argentina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telecom-argentina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telecom.com.ar
coverage:
  checked: '2026-12-22'
  detail: Developer portal at https://www.personal.com.ar/tech is a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.personal.com.ar/tech
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: Telecom Argentina S.A. is a leading telecommunications provider in Argentina, offering a wide range of services including mobile, fixed line, broadband internet, and digital solutions for enterprises and consumers. The company focuses on innovation, network expansion, and digital transformation initiatives such as Personal Tech, aiming to deliver advanced connectivity, cloud infrastructure, cybersecurity, and IoT services across the country. It operates under the brand Telecom Argentina and is part of the larger Grupo Telecom group, serving millions of customers nationwide.
layout: provider
modified: '2026-12-22'
name: Telecom Argentina
nav: Providers
network: true
overview: Telecom Argentina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Argentina, and Mobile.
random_paper: 23
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telecom Argentina Domain Security
  slug: telecom-argentina-domain-security
  summary_line: TLSv1.3
slug: telecom-argentina
tags:
- Company
- Telecommunications
- Argentina
- Mobile
website: https://www.telecom.com.ar
---
