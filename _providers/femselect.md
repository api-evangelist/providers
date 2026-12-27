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
  href: https://artifacts.apis.io/femselect/hosts/femselect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/femselect-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.femselect.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.femselect.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.femselect.com/management/
- group: auth
  href: https://artifacts.apis.io/femselect/security/femselect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/femselect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.femselect.com
coverage:
  checked: '2026-12-01'
  detail: The provider's website offers no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.femselect.com
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: FEMSelect Ltd. develops EnPlace, a minimally invasive, mesh‑free system for pelvic organ prolapse treatment. The company provides information for patients, clinicians and partners through its website, offering product details, educational resources, a symptom checker, and a privacy‑focused contact process. FEMSelect aims to improve women’s quality of life by delivering same‑day, FDA‑cleared procedures and supporting post‑market clinical studies.
image: https://www.femselect.com/wp-content/uploads/2019/04/Website-Slide-3.jpg
layout: provider
modified: '2026-12-01'
name: FEMSelect
nav: Providers
network: true
overview: FEMSelect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pelvic Organ Prolapse, Minimally Invasive Treatment, and FDA Cleared.
random_paper: 32
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 5.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FEMSelect Domain Security
  slug: femselect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: femselect
tags:
- Pelvic Organ Prolapse
- Minimally Invasive Treatment
- FDA Cleared
website: https://www.femselect.com
---
