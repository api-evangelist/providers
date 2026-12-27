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
- group: agent
  href: https://artifacts.apis.io/zipdoc/llms/zipdoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zipdoc-llms.txt
- group: other
  href: https://artifacts.apis.io/zipdoc/hosts/zipdoc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zipdoc-hosts.yml
- group: other
  href: https://artifacts.apis.io/zipdoc/vendors/zipdoc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zipdoc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zipdoc/security/zipdoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zipdoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zipdoc.com
coverage:
  checked: '2026-12-25'
  detail: Zipdoc provides urgent care services and does not expose any public API.
  evidence:
  - status: 200
    url: https://zipdoc.com
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: ZipDoc delivers non‑emergency urgent care at home for families in Rockland County, Monroe & Kiryas Joel, Brooklyn, and Upstate New York. It combines real‑time virtual visits with on‑site medical technicians who perform rapid diagnostics, blood work, and treatments, and a licensed provider conducts the consultation via video. The service is covered by most NY and NJ insurance plans and operates seven days a week.
image: https://zipdoc.com/assets/photo-arrival.jpg
layout: provider
modified: '2026-12-25'
name: Zipdoc
nav: Providers
network: true
overview: Zipdoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Urgent Care, Telehealth, In-Home Care, Diagnostics, and Health Services.
random_paper: 9
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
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
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zipdoc Domain Security
  slug: zipdoc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zipdoc
tags:
- Urgent Care
- Telehealth
- In-Home Care
- Diagnostics
- Health Services
- Family Care
website: https://zipdoc.com
---
