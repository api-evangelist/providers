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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sonalasense/llms/sonalasense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonalasense-llms.txt
- group: agent
  href: https://artifacts.apis.io/sonalasense/well-known/sonalasense-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonalasense-well-known.yml
- group: other
  href: https://artifacts.apis.io/sonalasense/hosts/sonalasense-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sonalasense-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonalasense/vendors/sonalasense-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sonalasense-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonalasense.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonalasense.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonalasense.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.sonalasense.com/leadership
- group: auth
  href: https://artifacts.apis.io/sonalasense/security/sonalasense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonalasense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonalasense.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.sonalasense.com/mcp
  - status: 200
    url: https://www.sonalasense.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: SonALAsense develops sonodynamic therapy (SDT) for brain cancer, combining the investigational drug SONALA-001 with focused ultrasound to activate a photosensitizer that kills tumor cells. The company focuses on treating diffuse intrinsic pontine glioma (DIPG) and other pediatric brain tumors, reporting early-phase clinical data showing tumor regression and safety. It provides information for patients, clinicians, investors, and partners, and offers a privacy policy and terms of use on its site.
image: https://static.wixstatic.com/media/a86145_9c3aba434f2a4baba033e46137be0ea6~mv2.jpg/v1/fill/w_2500,h_1913,al_c/a86145_9c3aba434f2a4baba033e46137be0ea6~mv2.jpg
layout: provider
modified: '2026-12-22'
name: SonALAsense
nav: Providers
network: true
overview: SonALAsense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Healthcare, Oncology, and Sonodynamic Therapy.
random_paper: 20
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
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
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SonALAsense Domain Security
  slug: sonalasense-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sonalasense
tags:
- Company
- Biotechnology
- Healthcare
- Oncology
- Sonodynamic Therapy
website: https://www.sonalasense.com/
---
