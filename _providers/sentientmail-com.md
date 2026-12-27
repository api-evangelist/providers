---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sentientmail-com/plans/sentientmail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentientmail-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sentientmail-com/llms/sentientmail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentientmail-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sentientmail-com/well-known/sentientmail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentientmail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sentientmail-com/hosts/sentientmail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sentientmail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sentientmail-com/vendors/sentientmail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sentientmail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sentientmail-com/security/sentientmail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentientmail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sentientmail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sentientmail.com/help.html
- group: commercial
  title: ''
  type: Pricing
  url: https://sentientmail.com/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentientmail.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentientmail.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://sentientmail.com/support.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.sentientmail.com/api/mcp
  - status: 200
    url: https://sentientmail.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: SentientMail is an AI‑first email marketing platform that offers enterprise‑grade journey automation, segmentation, dynamic content, and deliverability tools powered by large language models. It enables businesses to migrate from legacy ESPs without rewriting templates, providing AI‑driven personalization, one‑click imports from major platforms, and a sandbox for testing. The service includes robust security, multi‑tenant isolation, and extensive analytics, positioning itself as a modern, AI‑enhanced alternative to traditional email service providers.
layout: provider
modified: '2026-11-24'
name: SentientMail
nav: Providers
network: true
overview: 'SentientMail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Artificial Intelligence, Automation, Segmentation, and Enterprise.


  SentientMail''s developer surface includes documentation, pricing, support, and 9 more developer resources.'
plans:
- name: SentientMail Plans Pricing
  plan_count: 4
  slug: sentientmail-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: SentientMail Rate Limits
  slug: sentientmail-com-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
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
  name: SentientMail Domain Security
  slug: sentientmail-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sentientmail-com
tags:
- Email Marketing
- Artificial Intelligence
- Automation
- Segmentation
- Enterprise
website: https://sentientmail.com/
---
