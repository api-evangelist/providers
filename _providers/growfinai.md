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
api_count: 1
apis:
- description: Growfin provides an Accounts Receivable automation platform with AI agents. Documentation is available at the website but no machine‑readable API contract was found.
  name: Growfin API
  slug: growfin-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/growfinai/llms/growfinai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growfinai-llms.txt
- group: other
  href: https://artifacts.apis.io/growfinai/hosts/growfinai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growfinai-hosts.yml
- group: other
  href: https://artifacts.apis.io/growfinai/vendors/growfinai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growfinai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/growfinai/security/growfinai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growfinai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.growfin.ai/
coverage:
  checked: '2026-12-03'
  detail: The Growfin website renders its documentation via JavaScript, preventing machine‑readable API specs from being discovered.
  evidence:
  - status: 200
    url: https://www.growfin.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: 'Growfinai is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-02'
name: Growfinai
nav: Providers
network: true
overview: Growfinai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 6
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growfinai/growfinai-2026-12-08T213432.png
security:
- kind: domain-security
  name: Growfinai Domain Security
  slug: growfinai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: growfinai
tags:
- Company
website: https://www.growfin.ai/
---
