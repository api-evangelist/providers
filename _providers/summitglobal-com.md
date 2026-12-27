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
- group: company
  title: ''
  type: Blog
  url: https://summitglobal.com/blog
- group: agent
  href: https://artifacts.apis.io/summitglobal-com/llms/summitglobal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/summitglobal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/summitglobal-com/hosts/summitglobal-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/summitglobal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/summitglobal-com/vendors/summitglobal-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/summitglobal-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/summitglobal-com/security/summitglobal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summitglobal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://summitglobal.com/
coverage:
  checked: '2026-12-24'
  detail: summitglobal.com now serves only a closure notice stating Summit ceased operations on 30 September 2026 and disabled all dashboard access, spenmo.com serves a notice that Spenmo closed on 14 August 2025, and neither site nor the llms.txt names any developer API.
  evidence:
  - status: 200
    url: https://summitglobal.com/
  - status: 200
    url: https://spenmo.com/
  - status: 200
    url: https://summitglobal.com/llms.txt
  - status: 404
    url: https://summitglobal.com/integrations
  reason: defunct
  state: none
created: '2026-12-23'
description: Summit (Summit Global Pte Ltd, Singapore; formerly Spenmo, a Y Combinator-backed company whose YC listing now points at summitglobal.com) was a spend management platform for Singapore businesses covering employee expense claims, vendor invoice processing, corporate card reconciliation and accounting software sync. Spenmo ceased operations on 14 August 2025 and Summit announced on its homepage that it officially ceased operations on 30 September 2026, with dashboard access permanently disabled. No public developer API was ever published.
image: https://summitglobal.com/hubfs/summit%20expense%20management%20SECONDARY%20LOGO%20w%20BORDER.png
layout: provider
modified: '2026-12-24'
name: Summit
nav: Providers
network: true
overview: 'Summit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Spend Management, Expense Management, and Accounts Payable.


  Summit''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Summit Domain Security
  slug: summitglobal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: summitglobal-com
tags:
- Company
- Defunct
- Spend Management
- Expense Management
- Accounts Payable
- Singapore
website: https://summitglobal.com/
---
