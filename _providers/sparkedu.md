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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Sparkedu as described on their documentation site.
  name: Sparkedu API
  slug: sparkedu-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sparkedu/hosts/sparkedu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkedu-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.sparkedu.com/
- group: auth
  href: https://artifacts.apis.io/sparkedu/security/sparkedu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkedu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkedu.com
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 401
    url: https://api.sparkedu.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Spark Education offers live, small‑group online mathematics classes for children aged 5–12. The programme uses the Singapore Math approach and provides instruction in Chinese, English, or bilingual formats. Classes aim to strengthen school math foundations and develop problem‑solving and modeling skills.
layout: provider
modified: '2026-12-14'
name: Sparkedu
nav: Providers
network: true
overview: 'Sparkedu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Online Education, K-12, Live Classes, Singapore Math, and Bilingual Education.


  Sparkedu''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 18.4
      score: 1.4
      weight: 0.15
    base: 5.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.27
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sparkedu Domain Security
  slug: sparkedu-domain-security
  summary_line: TLSv1.2 · DMARC
slug: sparkedu
tags:
- Online Education
- K-12
- Live Classes
- Singapore Math
- Bilingual Education
website: https://sparkedu.com
---
