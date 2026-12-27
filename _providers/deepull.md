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
  href: https://artifacts.apis.io/deepull/hosts/deepull-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepull-hosts.yml
- group: auth
  href: https://artifacts.apis.io/deepull/security/deepull-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepull-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepull.com
- group: company
  title: ''
  type: Blog
  url: https://deepull.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepull.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deepull.com/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://deepull.com/contact/
- group: docs
  title: ''
  type: Documentation
  url: https://deepull.com/docs
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://deepull.com
  - status: 403
    url: https://equityzen.com/company/deepull
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Deepull develops direct-from-blood multiplex PCR technology targeting 95% of sepsis‑causing pathogens, aiming to provide rapid (≈1 hour) identification of pathogens and antibiotic‑resistance markers. The company focuses on early detection to reduce sepsis morbidity and mortality, offering a diagnostic platform for hospitals. Deepull’s mission is to empower clinicians with fast, accurate blood‑based testing, improving patient outcomes and supporting antimicrobial stewardship.
image: https://deepull.com/content/thumbs/2048_/content/imgsxml/galerias/panel_hero/1/big-original1398.jpg
layout: provider
modified: '2026-11-30'
name: Deepull
nav: Providers
network: true
overview: 'Deepull is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Diagnostics, Biotechnology, Sepsis, and PCR.


  Deepull''s developer surface includes engineering blog, support, documentation, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deepull Domain Security
  slug: deepull-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepull
tags:
- Healthcare
- Diagnostics
- Biotechnology
- Sepsis
- PCR
website: https://deepull.com
---
