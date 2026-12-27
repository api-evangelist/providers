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
  href: https://artifacts.apis.io/signado-io/plans/signado-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signado-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/signado-io/llms/signado-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signado-io-llms.txt
- group: other
  href: https://artifacts.apis.io/signado-io/hosts/signado-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signado-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/signado-io/vendors/signado-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signado-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://signado.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://signado.io/help/getting-started
- group: auth
  href: https://artifacts.apis.io/signado-io/security/signado-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signado-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signado.io/
- group: docs
  title: ''
  type: Documentation
  url: https://signado.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://signado.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://signado.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signado.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signado.io/legal/privacy
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are JavaScript-rendered and provide no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 404
    url: https://api.signado.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Signado provides a LinkedIn lead generation platform for agencies, consultants, and B2B teams. It discovers LinkedIn posts and comments relevant to a user’s services, extracts contact details, scores fit, and suggests outreach messages. The SaaS tool offers automated lead sourcing, email discovery, and integration with AI assistants, without requiring users to log into LinkedIn directly. Pricing plans start at $39/month for 1,000 credits, with higher tiers for larger agencies.
image: https://signado.io/og-image.png
layout: provider
modified: '2026-11-24'
name: Signado
nav: Providers
network: true
overview: 'Signado is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lead Generation, LinkedIn, Sales Outreach, B2B Software, and Agency Tools.


  Signado''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Signado Plans Pricing
  plan_count: 1
  slug: signado-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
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
  name: Signado Domain Security
  slug: signado-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signado-io
tags:
- Lead Generation
- LinkedIn
- Sales Outreach
- B2B Software
- Agency Tools
website: https://signado.io/
---
