---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sitectrl-ai/plans/sitectrl-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitectrl-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sitectrl-ai/llms/sitectrl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitectrl-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/sitectrl-ai/hosts/sitectrl-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitectrl-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitectrl-ai/vendors/sitectrl-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitectrl-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://sitectrl.ai/help/use-your-own-domain
- group: auth
  title: ''
  type: Security
  url: https://sitectrl.ai/security
- group: start
  title: ''
  type: Login
  url: https://sitectrl.ai/login
- group: auth
  href: https://artifacts.apis.io/sitectrl-ai/security/sitectrl-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sitectrl-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sitectrl-ai/security/sitectrl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitectrl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitectrl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://sitectrl.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://sitectrl.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitectrl.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitectrl.ai/privacy
coverage:
  checked: '2026-11-25'
  detail: The provider's documentation at https://sitectrl.ai/mcp is rendered via JavaScript and contains no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://sitectrl.ai/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: SiteCTRL provides an AI‑powered website operating system for small businesses, clubs, and local services. It lets users build, host, and continuously improve their sites by describing changes in plain language. The platform includes built‑in analytics, domain and email hosting, and integrates with AI assistants like Claude and ChatGPT via an MCP server. SiteCTRL emphasizes privacy, offering private data storage and no third‑party tag managers.
image: https://sitectrl.ai/opengraph-image?e3e707866a22c2b5
layout: provider
modified: '2026-11-25'
name: SiteCTRL
nav: Providers
network: true
overview: 'SiteCTRL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Small Business, No-Code, and Privacy.


  SiteCTRL''s developer surface includes support, documentation, pricing, and 11 more developer resources.'
plans:
- name: SiteCTRL Plans Pricing
  plan_count: 3
  slug: sitectrl-ai-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 23.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SiteCTRL Domain Security
  slug: sitectrl-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: SiteCTRL Trust Center
  slug: sitectrl-ai-trust-center
  summary_line: trust center published
slug: sitectrl-ai
tags:
- Artificial Intelligence
- Website Builder
- Small Business
- No-Code
- Privacy
website: https://sitectrl.ai/
---
