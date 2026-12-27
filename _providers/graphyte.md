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
  href: https://artifacts.apis.io/graphyte/llms/graphyte-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphyte-llms.txt
- group: other
  href: https://artifacts.apis.io/graphyte/hosts/graphyte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphyte-hosts.yml
- group: other
  href: https://artifacts.apis.io/graphyte/vendors/graphyte-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphyte-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphyte.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/graphyte/security/graphyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphyte-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graphyte.com/
coverage:
  checked: '2026-12-03'
  detail: Graphyte provides carbon removal hardware and services and does not expose a software API.
  evidence:
  - status: 200
    url: https://graphyte.com/
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Graphyte delivers engineered carbon removal systems that convert agricultural and forestry residues into stable carbon stored for over a thousand years. The company operates at scale, offering community‑integrated projects that lock away carbon while providing economic benefits to local partners. Their platform includes a suite of tools for measuring impact, engaging communities, and managing long‑term carbon storage, positioning Graphyte as a leader in sustainable carbon sequestration solutions.
image: https://graphyte.com/wp-content/uploads/2026/09/graphytefavicon512.png
layout: provider
modified: '2026-12-02'
name: Graphyte
nav: Providers
network: true
overview: Graphyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon, Sustainability, Climate Tech, Carbon Removal, and Agriculture.
random_paper: 28
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/graphyte/graphyte-2026-12-08T213134.png
security:
- kind: domain-security
  name: Graphyte Domain Security
  slug: graphyte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: graphyte
tags:
- Carbon
- Sustainability
- Climate Tech
- Carbon Removal
- Agriculture
website: https://graphyte.com/
---
