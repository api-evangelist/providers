---
access_model:
  confidence: low
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/judgeip-com/plans/judgeip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/judgeip-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/judgeip-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/judgeip-com/llms/judgeip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/judgeip-com-llms.txt
- group: other
  href: https://artifacts.apis.io/judgeip-com/hosts/judgeip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/judgeip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/judgeip-com/vendors/judgeip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/judgeip-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://judgeip.com/pricing
- group: auth
  href: https://artifacts.apis.io/judgeip-com/security/judgeip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/judgeip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://judgeip.com
- group: docs
  title: ''
  type: Documentation
  url: https://judgeip.com/api-docs
- group: operate
  title: ''
  type: StatusPage
  url: https://judgeip.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://judgeip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://judgeip.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://judgeip.com/api-docs
created: '2026-12-12'
description: JudgeIP provides free, key‑less IP purity and risk assessment APIs. Users can query their own IP or any target IP via simple HTTP GET endpoints to receive plain‑text, JSON, or detailed reports including ASN, location, network type, proxy/VPN detection, blacklist status, and risk scoring. The service aggregates data from multiple public sources such as ipapi.is, ipquery.io, proxycheck.io, RIPEstat, Shodan, and Cloudflare, and offers an MCP JSON‑RPC endpoint for AI agents. No authentication is required, making it suitable for scripts, CLI tools, and integration into AI workflows.
image: https://judgeip.com/og.png
layout: provider
modified: '2026-12-12'
name: JudgeIP
nav: Providers
network: true
overview: 'JudgeIP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP, Purity, Risk Management, and Free.


  JudgeIP''s developer surface includes pricing, documentation, API reference, and 10 more developer resources.'
plans:
- name: JudgeIP Plans Pricing
  plan_count: 5
  slug: judgeip-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 22.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JudgeIP Domain Security
  slug: judgeip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: judgeip-com
tags:
- Company
- IP
- Purity
- Risk Management
- Free
website: https://judgeip.com
---
