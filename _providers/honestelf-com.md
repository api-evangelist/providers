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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/honestelf-com/llms/honestelf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honestelf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/honestelf-com/well-known/honestelf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honestelf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/honestelf-com/hosts/honestelf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honestelf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/honestelf-com/vendors/honestelf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honestelf-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honestelf.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.honestelf.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honestelf.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.honestelf.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.honestelf.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.honestelf.com/blog
- group: auth
  href: https://artifacts.apis.io/honestelf-com/security/honestelf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honestelf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honestelf.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages exist but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://www.honestelf.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Honest Elf is a Texas Electronic Filing Service Provider (EFSP) that helps individuals and law firms prepare, submit, and track court filings online. The platform offers a secure, user‑friendly portal for managing legal documents, tracking case status, and ensuring compliance with Texas court requirements. It aims to streamline the filing process for both private citizens and legal professionals.
layout: provider
modified: '2026-11-11'
name: Honest Elf
nav: Providers
network: true
overview: 'Honest Elf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EFSP, Texas, Legal Tech, Filings, and Court.


  Honest Elf''s developer surface includes support, documentation, engineering blog, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honestelf-com/honestelf-com-2026-12-08T214940.png
security:
- kind: domain-security
  name: Honest Elf Domain Security
  slug: honestelf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honestelf-com
tags:
- EFSP
- Texas
- Legal Tech
- Filings
- Court
website: https://honestelf.com/
---
