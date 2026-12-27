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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ironsheepdog/plans/ironsheepdog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironsheepdog-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ironsheepdog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ironsheepdog/hosts/ironsheepdog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironsheepdog-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironsheepdog/vendors/ironsheepdog-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironsheepdog-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironsheepdog.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ironsheepdog.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ironsheepdog.com/pricing-plans
- group: auth
  href: https://artifacts.apis.io/ironsheepdog/security/ironsheepdog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ironsheepdog-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ironsheepdog/security/ironsheepdog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironsheepdog-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ironsheepdog.com
- group: operate
  title: ''
  type: Support
  url: https://www.ironsheepdog.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.ironsheepdog.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.ironsheepdog.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Iron Sheepdog provides a modern platform for dump‑truck logistics, offering dispatch, GPS load tracking, reporting, digital tickets, invoicing, and hauler payments. The company emphasizes a blend of cutting‑edge technology with personalized service, ensuring customers benefit from innovative solutions while receiving human‑focused support. Their platform connects brokers, contractors, and haulers, streamlining operations from dispatch to payment, and includes features such as real‑time tracking, automated invoicing, and a secure payment gateway.
layout: provider
modified: '2026-12-04'
name: Iron Sheepdog
nav: Providers
network: true
overview: 'Iron Sheepdog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Dispatch, Tracking, Payments, and Hauling.


  Iron Sheepdog''s developer surface includes pricing, support, engineering blog, and 9 more developer resources.'
plans:
- name: Iron Sheepdog Plans Pricing
  plan_count: 2
  slug: ironsheepdog-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ironsheepdog/ironsheepdog-2026-12-08T221320.png
security:
- kind: domain-security
  name: Iron Sheepdog Domain Security
  slug: ironsheepdog-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Iron Sheepdog Trust Center
  slug: ironsheepdog-trust-center
  summary_line: trust center published
slug: ironsheepdog
tags:
- Logistics
- Dispatch
- Tracking
- Payments
- Hauling
- Brokerage
- Contractor
website: https://www.ironsheepdog.com
---
