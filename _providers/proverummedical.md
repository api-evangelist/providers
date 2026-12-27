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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/proverummedical/llms/proverummedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proverummedical-llms.txt
- group: agent
  href: https://artifacts.apis.io/proverummedical/well-known/proverummedical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proverummedical-well-known.yml
- group: other
  href: https://artifacts.apis.io/proverummedical/hosts/proverummedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proverummedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/proverummedical/vendors/proverummedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proverummedical-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.proverummedical.com/news
- group: auth
  href: https://artifacts.apis.io/proverummedical/security/proverummedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proverummedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proverummedical.com
coverage:
  checked: '2026-12-20'
  detail: OpenAPI spec endpoints on api.proverummedical.com returned no content, indicating no machine‑readable contract is available.
  evidence:
  - status: 0
    url: https://api.proverummedical.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: ProVerum Medical provides the ProVee System, a nitinol stent and flexible delivery device designed to treat benign prostatic hyperplasia (BPH) by opening the obstructed prostatic urethra. The system is intended for use by clinicians treating patients with an enlarged prostate to alleviate lower urinary tract symptoms without cutting, piercing, or heating prostate tissue. It offers a universal‑fit, reversible stent that can be retrieved at any time and is delivered through a low‑profile (16 Fr) catheter under direct visualization.
layout: provider
modified: '2026-12-20'
name: Proverummedical
nav: Providers
network: true
overview: Proverummedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include BPH, Stent, and Interventional Therapy.
random_paper: 15
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proverummedical Domain Security
  slug: proverummedical-domain-security
  summary_line: TLSv1.3 · HSTS
slug: proverummedical
tags:
- BPH
- Stent
- Interventional Therapy
website: https://www.proverummedical.com
---
