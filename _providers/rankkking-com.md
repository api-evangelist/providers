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
    agent_card: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/rankkking-com/plans/rankkking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankkking-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rankkking-com/llms/rankkking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankkking-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankkking-com/well-known/rankkking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankkking-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankkking-com/hosts/rankkking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankkking-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankkking-com/vendors/rankkking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankkking-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://rankkking.com/pricing-plans/
- group: other
  title: ''
  type: Leadership
  url: https://rankkking.com/team/dan-smith/
- group: auth
  href: https://artifacts.apis.io/rankkking-com/security/rankkking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankkking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankkking.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankkking.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankkking.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://rankkking.com/blog-classic/
- group: operate
  title: ''
  type: Contact
  url: https://rankkking.com/contacts/
coverage:
  checked: '2026-11-22'
  detail: Documentation page https://rankkking.com/docs/ returns 404, providing no machine‑readable API spec.
  evidence:
  - status: 404
    url: https://rankkking.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rankkking is a leading AI automation agency offering no-code solutions to streamline business operations and transform daily tasks with AI-powered services. The company focuses on delivering custom workflows, integrating AI tools across platforms, and providing consulting to help enterprises adopt intelligent automation without extensive coding. Their services include process optimization, chatbot creation, data extraction, and workflow orchestration, aimed at improving efficiency and reducing manual effort across various industries.
layout: provider
modified: '2026-11-22'
name: Rankkking
nav: Providers
network: true
overview: 'Rankkking is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Automation, Social Media, SEO, Email Marketing, and PPC Advertising.


  Rankkking''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Rankkking Plans Pricing
  plan_count: 4
  slug: rankkking-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rankkking Domain Security
  slug: rankkking-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rankkking-com
tags:
- AI Automation
- Social Media
- SEO
- Email Marketing
- PPC Advertising
- Content Creation
- Customer Service
- Telegram
website: https://rankkking.com/
---
