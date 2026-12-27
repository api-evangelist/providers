---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/ande-ai/integrations/ande-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ande-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ande-ai/plans/ande-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ande-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ande-ai/lifecycle/ande-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ande-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ande-ai/well-known/ande-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ande-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ande-ai/well-known/ande-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ande-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ande-ai/hosts/ande-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ande-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ande-ai/vendors/ande-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ande-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ande.ai/
- group: auth
  href: https://artifacts.apis.io/ande-ai/security/ande-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ande-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ande.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://ande.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.ande.ai/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ande.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ande.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ande.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://ande.ai/login
created: '2026-12-09'
description: Ande is an AI-native enterprise entertainment platform that makes corporate entertainment effortless for the enterprises that book it and the vendors that serve them. It brings discovery, planning and booking of dining, catering, sporting events, experiences and gifting into one flow, with a vetted network of venues at negotiated corporate rates, policy compliance for finance, and real-time visibility into entertainment spend and ROI. Backed by Redpoint Ventures. No public developer API or documentation was found on its site.
image: https://ande.ai/marketing/media/site/og/ande-og-1200x630.png
layout: provider
modified: '2026-12-09'
name: Ande
nav: Providers
network: true
overview: 'Ande is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Entertainment, Spend Management, Expense Management, and Booking.


  Ande''s developer surface includes documentation, pricing, support, and 13 more developer resources.'
plans:
- name: Ande Plans Pricing
  plan_count: 2
  slug: ande-ai-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Ande Rate Limits
  slug: ande-ai-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 20.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ande Domain Security
  slug: ande-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ande-ai
tags:
- Company
- Corporate Entertainment
- Spend Management
- Expense Management
- Booking
- Hospitality
- Enterprise
- Artificial Intelligence
website: https://ande.ai
---
