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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/replikit-ai/plans/replikit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replikit-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/replikit-ai/llms/replikit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replikit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/replikit-ai/hosts/replikit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replikit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/replikit-ai/vendors/replikit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replikit-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kitana.replikit.ai/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://replikit.ai/docs/get-started/introduction
- group: auth
  href: https://artifacts.apis.io/replikit-ai/security/replikit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replikit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://replikit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://replikit.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://replikit.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://replikit.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitana.replikit.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kitana.replikit.ai/terms
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://replikit.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RepliKit provides smart template tools for modern design teams, turning Figma designs into editable, brand‑compliant templates. It offers a plugin, Kitana AI reviewer, and a self‑service platform for creating, managing, and exporting branded assets across multiple languages and formats. The service includes free and paid plans, integrates with Figma, and targets marketers, designers, and agencies seeking scalable content production.
image: https://replikit.ai/og-image.png
layout: provider
modified: '2026-11-23'
name: RepliKit
nav: Providers
network: true
overview: 'RepliKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Templates, Figma, and Artificial Intelligence.


  RepliKit''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: RepliKit Plans Pricing
  plan_count: 2
  slug: replikit-ai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 20.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RepliKit Domain Security
  slug: replikit-ai-domain-security
  summary_line: TLSv1.3
slug: replikit-ai
tags:
- Company
- Design
- Templates
- Figma
- Artificial Intelligence
- Branding
website: https://replikit.ai/
---
