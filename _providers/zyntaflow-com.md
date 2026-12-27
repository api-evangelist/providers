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
  band: agent-aware
  dimensions:
    agent_card: near-conformant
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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zyntaflow-com/plans/zyntaflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zyntaflow-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/security/zyntaflow-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zyntaflow-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zyntaflow-com/conformance/zyntaflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zyntaflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zyntaflow-com/llms/zyntaflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zyntaflow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zyntaflow-com/a2a/zyntaflow-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zyntaflow-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/well-known/zyntaflow-com-zyntaflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zyntaflow-com-zyntaflow-security.txt
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/well-known/zyntaflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zyntaflow-com-security.txt
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/well-known/zyntaflow-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zyntaflow-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/zyntaflow-com/well-known/zyntaflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zyntaflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zyntaflow-com/hosts/zyntaflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zyntaflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zyntaflow-com/vendors/zyntaflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zyntaflow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zyntaflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zyntaflow.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.zyntaflow.com/login
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/security/zyntaflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zyntaflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zyntaflow-com/security/zyntaflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zyntaflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zyntaflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zyntaflow.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.zyntaflow.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zyntaflow.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zyntaflow.com/blog
- group: operate
  title: ''
  type: Support
  url: https://app.zyntaflow.com/support
coverage:
  checked: '2026-11-29'
  detail: The MCP documentation page is a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.zyntaflow.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zynta Flow provides AI‑powered social media performance software that helps creators, brands, and agencies generate, schedule, and publish carousel posts across Instagram, LinkedIn, TikTok, and Bluesky. The platform automates copywriting, design, and posting while offering analytics to track engagement, enabling teams to maintain a consistent brand presence with minimal effort.
layout: provider
modified: '2026-11-29'
name: Zynta Flow
nav: Providers
network: true
overview: 'Zynta Flow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Marketing, Automation, and Content Creation.


  Zynta Flow''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Zynta Flow Plans Pricing
  plan_count: 4
  slug: zyntaflow-com-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zynta Flow Domain Security
  slug: zyntaflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zynta Flow Vulnerability Disclosure
  slug: zyntaflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zyntaflow-com
tags:
- Social Media
- Artificial Intelligence
- Marketing
- Automation
- Content Creation
- Software-as-a-Service
website: https://zyntaflow.com/
---
