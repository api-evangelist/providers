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
- description: Zyphra provides AI model inference and optimization services via its cloud platform.
  name: Zyphra Platform API
  slug: zyphra-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/zyphra-technologies/llms/zyphra-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zyphra-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/zyphra-technologies/hosts/zyphra-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zyphra-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/zyphra-technologies/vendors/zyphra-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zyphra-technologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zyphra-technologies/security/zyphra-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zyphra-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zyphra.com
- group: operate
  title: ''
  type: Support
  url: https://zyphra.com/contact-sales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zyphra
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zyphra.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zyphra.com/legal/privacy-policy
coverage:
  checked: '2026-12-18'
  detail: Provider docs are served as JavaScript-rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://zyphra.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Zyphra Technologies builds AI-driven platforms that empower organizations to own and customize their intelligence. Their mission is to provide freedom in the age of superintelligence, offering solutions such as MAIA, Optimization Engine, Customization Studio, and enterprise-grade services. Zyphra serves startups, enterprises, and hyperscale research models, focusing on human-aligned open intelligence.
image: https://cdn.sanity.io/images/6pyafx7r/production/d4949d6090b265c5f2b7d030e9160ed9cd68181b-2400x1260.jpg?w=1200&h=630&fm=jpg&q=85&fit=crop
layout: provider
modified: '2026-12-18'
name: Zyphra Technologies
nav: Providers
network: true
overview: 'Zyphra Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Optimization Engine, Open Models, Customization Studio, and AI Agents.


  Zyphra Technologies'' developer surface includes support and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zyphra Technologies Domain Security
  slug: zyphra-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zyphra-technologies
tags:
- Cloud
- Optimization Engine
- Open Models
- Customization Studio
- AI Agents
- Multisilicon Infrastructure
- Research
website: https://zyphra.com
---
