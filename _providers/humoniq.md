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
  href: https://artifacts.apis.io/humoniq/integrations/humoniq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humoniq-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/humoniq/plans/humoniq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humoniq-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/humoniq/hosts/humoniq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humoniq-hosts.yml
- group: other
  href: https://artifacts.apis.io/humoniq/vendors/humoniq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humoniq-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.humoniq.ai/
- group: auth
  href: https://artifacts.apis.io/humoniq/security/humoniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humoniq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humoniq.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://humoniq.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.humoniq.ai
- group: operate
  title: ''
  type: Contact
  url: https://humoniq.ai/contact
- group: other
  title: ''
  type: Leadership
  url: https://humoniq.ai/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humoniq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humoniq.ai/privacy
created: '2026-12-16'
description: Humoniq builds AI customer support for airlines, automating passenger requests end-to-end across chat, phone and email directly inside an airline's own systems. Its products are Aero Chat (chat), Aero Voice (phone) and Aero Dynamic (proactive disruption handling such as re-accommodation), covering answers, booking lookups, rebooking, cancellations, refunds and seat or baggage changes, priced per resolution. The company is backed by Y Combinator. No public developer API or documentation is published on its site.
image: https://humoniq.ai/social-card-resolution-hq.png
layout: provider
modified: '2026-12-16'
name: Humoniq
nav: Providers
network: true
overview: 'Humoniq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Airlines, Travel, Customer Service, and Artificial Intelligence.


  Humoniq''s developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: Humoniq Plans Pricing
  plan_count: 1
  slug: humoniq-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Humoniq Rate Limits
  slug: humoniq-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 17.9
      score: 9.5
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Humoniq Domain Security
  slug: humoniq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humoniq
tags:
- Company
- Airlines
- Travel
- Customer Service
- Artificial Intelligence
- Conversational AI
- Voice AI
- Y Combinator
website: https://humoniq.ai
---
