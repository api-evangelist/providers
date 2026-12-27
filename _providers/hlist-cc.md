---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hlist-cc/plans/hlist-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hlist-cc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hlist-cc/llms/hlist-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hlist-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/hlist-cc/hosts/hlist-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hlist-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/hlist-cc/vendors/hlist-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hlist-cc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hlist-cc/security/hlist-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hlist-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hlist.cc/
- group: commercial
  title: ''
  type: Pricing
  url: https://hlist.cc/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hlist.cc/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hlist.cc/privacy/
- group: company
  title: ''
  type: Blog
  url: https://hlist.cc/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shaitrish/37studio
coverage:
  checked: '2026-11-11'
  detail: HList provides a directory of AI tools but does not expose a public API or developer documentation.
  evidence:
  - status: 404
    url: https://hlist.cc/api/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: HList (hlist.cc) is an honest, verified directory of AI tools. It provides plain, factual descriptions, real limitations, and verified pricing tiers for over 470 tools. The site includes machine‑readable exits such as llms.txt, tools.json, and an MCP endpoint, and tracks China‑accessibility data. The directory is maintained by founder Huang Shaoqiang and aims to offer transparent, no‑hype information for users and developers.
image: https://hlist.cc/og-default.png
layout: provider
modified: '2026-11-11'
name: HList
nav: Providers
network: true
overview: 'HList is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Directory, Tools, and Open Data.


  HList''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: HList Plans Pricing
  plan_count: 4
  slug: hlist-cc-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 13.3
      score: 7.9
      weight: 0.15
    base: 16.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hlist-cc/hlist-cc-2026-12-08T214819.png
security:
- kind: domain-security
  name: HList Domain Security
  slug: hlist-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hlist-cc
tags:
- Company
- Artificial Intelligence
- Directory
- Tools
- Open Data
website: https://hlist.cc/
---
