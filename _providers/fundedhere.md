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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fundedhere/llms/fundedhere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundedhere-llms.txt
- group: agent
  href: https://artifacts.apis.io/fundedhere/well-known/fundedhere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundedhere-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundedhere/hosts/fundedhere-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fundedhere-hosts.yml
- group: other
  href: https://artifacts.apis.io/fundedhere/vendors/fundedhere-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fundedhere-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fundedhere/security/fundedhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundedhere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundedhere.com
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.fundedhere.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundedhere.com/privacy-policy
coverage:
  checked: '2026-12-02'
  detail: The FundedHere website provides only marketing pages with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.fundedhere.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: FundedHere provides financing solutions for Southeast Asian e‑sellers, offering capital, ecosystem partners, and operational support to help online merchants scale faster and smarter. The platform connects sellers with investors, logistics partners, and marketing experts, delivering up to 100% co‑investment of inventory and marketing costs, and is licensed by the Monetary Authority of Singapore.
layout: provider
modified: '2026-12-02'
name: Fundedhere
nav: Providers
network: true
overview: Fundedhere is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Funding, E-Commerce, Capital, Supply Chain, and Marketplace.
random_paper: 10
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 1.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundedhere/fundedhere-2026-12-08T211031.png
security:
- kind: domain-security
  name: Fundedhere Domain Security
  slug: fundedhere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fundedhere
tags:
- Funding
- E-Commerce
- Capital
- Supply Chain
- Marketplace
- Investment
website: https://fundedhere.com
---
