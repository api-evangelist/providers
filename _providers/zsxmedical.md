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
    agentic_commerce: platform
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
  score: 23.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/zsxmedical/llms/zsxmedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zsxmedical-llms.txt
- group: agent
  href: https://artifacts.apis.io/zsxmedical/well-known/zsxmedical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zsxmedical-well-known.yml
- group: other
  href: https://artifacts.apis.io/zsxmedical/hosts/zsxmedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zsxmedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/zsxmedical/vendors/zsxmedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zsxmedical-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.zsxmedical.com/team
- group: auth
  href: https://artifacts.apis.io/zsxmedical/security/zsxmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zsxmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zsxmedical.com
coverage:
  checked: '2026-12-25'
  detail: The provider’s website offers documentation but no discoverable OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.zsxmedical.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: ZSX Medical, LLC is a clinical‑stage medical device company developing Zip‑stitch, a surgical closure system for minimally‑invasive procedures. The system is intended to simplify difficult closures, such as vaginal cuff closure during laparoscopic hysterectomy, for physicians and hospitals while improving outcomes for patients. ZSX is conducting U.S. clinical studies to evaluate safety and efficacy and seeks funding to bring the product to market.
layout: provider
modified: '2026-12-25'
name: Zsxmedical
nav: Providers
network: true
overview: Zsxmedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Surgical Closure, Minimally Invasive Surgery, and Women's Health.
random_paper: 36
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zsxmedical Domain Security
  slug: zsxmedical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zsxmedical
tags:
- Surgical Closure
- Minimally Invasive Surgery
- Women's Health
website: https://www.zsxmedical.com
---
