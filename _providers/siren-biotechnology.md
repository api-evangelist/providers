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
- group: other
  href: https://artifacts.apis.io/siren-biotechnology/hosts/siren-biotechnology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siren-biotechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/siren-biotechnology/vendors/siren-biotechnology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/siren-biotechnology-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://sirenbiotechnology.com/team/
- group: auth
  href: https://artifacts.apis.io/siren-biotechnology/security/siren-biotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siren-biotechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sirenbiotechnology.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sirenbiotechnology.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sirenbiotechnology.com/terms-of-use/
coverage:
  checked: '2026-12-21'
  detail: Siren Biotechnology provides biotech services and does not expose a public API.
  evidence:
  - status: 200
    url: https://sirenbiotechnology.com/
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Siren Biotechnology is a biotechnology company focused on developing innovative AAV immuno‑gene therapies to treat cancer. Their platform aims to overcome challenges that have caused past therapies to fail, reimagining how to treat patients with advanced malignancies. The company positions itself as the first of its kind, striving to change the game for patients and clinicians alike. Through cutting‑edge research and clinical development, Siren Biotechnology seeks to bring transformative, targeted treatments to market, improving outcomes and quality of life for cancer patients.
layout: provider
modified: '2026-12-21'
name: Siren Biotechnology
nav: Providers
network: true
overview: Siren Biotechnology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gene Therapy, Immunotherapy, Cancer, Biotechnology, and AAV.
random_paper: 28
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Siren Biotechnology Domain Security
  slug: siren-biotechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: siren-biotechnology
tags:
- Gene Therapy
- Immunotherapy
- Cancer
- Biotechnology
- AAV
- Solid Tumor
website: https://sirenbiotechnology.com/
---
