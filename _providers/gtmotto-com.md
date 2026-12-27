---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at GTM Otto MCP docs.
  name: GTM Otto API
  slug: gtm-otto-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/gtmotto-com/plans/gtmotto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtmotto-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://gtmotto.com/privacy
- group: auth
  href: https://artifacts.apis.io/gtmotto-com/authentication/gtmotto-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gtmotto-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gtmotto-com/llms/gtmotto-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtmotto-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gtmotto-com/a2a/gtmotto-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gtmotto-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gtmotto-com/well-known/gtmotto-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gtmotto-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gtmotto-com/well-known/gtmotto-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtmotto-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtmotto-com/hosts/gtmotto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtmotto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtmotto-com/vendors/gtmotto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtmotto-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://gtmotto.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtmotto.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gtmotto.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gtmotto.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/gtmotto-com/security/gtmotto-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gtmotto-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gtmotto-com/security/gtmotto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtmotto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtmotto.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gtmotto.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gtmotto.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are HTML rendered without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://gtmotto.com/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GTM Otto is a LinkedIn automation SaaS that helps users generate leads, profile views, and conversations. It offers a self‑driving prospecting agent that searches, warms up, connects, and messages targets from the user’s own LinkedIn account, with human‑paced limits and one‑tap approval. Pricing starts at €99/month for unlimited leads. The platform integrates with Claude and ChatGPT for AI‑assisted outreach.
image: https://gtmotto.com/og-default.png
layout: provider
modified: '2026-11-10'
name: GTM Otto
nav: Providers
network: true
overview: 'GTM Otto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LinkedIn Automation, Software-as-a-Service, Sales, Artificial Intelligence, and Prospecting.


  GTM Otto''s developer surface includes authentication, support, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: GTM Otto Plans Pricing
  plan_count: 2
  slug: gtmotto-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gtmotto-com/gtmotto-com-2026-12-08T213514.png
security:
- kind: authentication
  name: GTM Otto Authentication
  slug: gtmotto-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: GTM Otto Domain Security
  slug: gtmotto-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: GTM Otto Vulnerability Disclosure
  slug: gtmotto-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gtmotto-com
tags:
- LinkedIn Automation
- Software-as-a-Service
- Sales
- Artificial Intelligence
- Prospecting
website: https://gtmotto.com/
---
