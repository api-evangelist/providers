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
  href: https://artifacts.apis.io/xenothera/well-known/xenothera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xenothera-well-known.yml
- group: other
  href: https://artifacts.apis.io/xenothera/hosts/xenothera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xenothera-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.xenothera.com/corporate-2/team/
- group: auth
  href: https://artifacts.apis.io/xenothera/security/xenothera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xenothera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xenothera.com/
- group: company
  title: ''
  type: Blog
  url: https://www.xenothera.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.xenothera.com/contact/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.xenothera.com/legal-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xenothera/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/xenothera
created: '2026-12-25'
description: XENOTHERA is a clinical-stage biotechnology company based in Nantes, France, that develops glyco-humanized polyclonal antibodies (GH-pAbs). Its platform removes xeno-antigen glycans such as Neu5Gc from multispecific polyclonal antibodies to lower immunogenicity, with a pipeline covering transplantation, infectious disease (COVID-19) and oncology programmes such as XON11 for pancreatic cancer. The company publishes no public developer API; this record covers its corporate web presence.
image: https://www.xenothera.com/wp-content/uploads/2021/12/logo-xenothera.svg
layout: provider
modified: '2026-12-25'
name: XENOTHERA
nav: Providers
network: true
overview: 'XENOTHERA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Antibodies, Immunotherapy, and Oncology.


  XENOTHERA''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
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
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XENOTHERA Domain Security
  slug: xenothera-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: xenothera
tags:
- Company
- Biotechnology
- Antibodies
- Immunotherapy
- Oncology
- Clinical Trials
- France
website: https://www.xenothera.com/
---
