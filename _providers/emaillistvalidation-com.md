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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/emaillistvalidation-com/plans/emaillistvalidation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emaillistvalidation-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emaillistvalidation-com/llms/emaillistvalidation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emaillistvalidation-com-llms.txt
- group: other
  href: https://artifacts.apis.io/emaillistvalidation-com/a2a/emaillistvalidation-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emaillistvalidation-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/emaillistvalidation-com/hosts/emaillistvalidation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emaillistvalidation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emaillistvalidation-com/vendors/emaillistvalidation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emaillistvalidation-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emaillistvalidation.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.emaillistvalidation.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://emaillistvalidation.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.emaillistvalidation.com/signin
- group: company
  title: ''
  type: Blog
  url: https://emaillistvalidation.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.emaillistvalidation.com/
- group: auth
  href: https://artifacts.apis.io/emaillistvalidation-com/security/emaillistvalidation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emaillistvalidation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emaillistvalidation.com/
coverage:
  checked: '2026-11-06'
  detail: Documentation site renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://help.emaillistvalidation.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Email List Validation provides a service to clean and validate email lists with over 99% accuracy, offering a money‑back guarantee. Trusted by more than 80,000 users, the platform allows uploading lists for free credits and supports bulk validation via API integration, helping businesses improve deliverability and reduce bounce rates.
image: https://emaillistvalidation.com/opengraph-image?9842016a9b7938b2
layout: provider
modified: '2026-11-06'
name: Email List Validation
nav: Providers
network: true
overview: 'Email List Validation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Verification, Data Cleaning, API Service, Marketing Tools, and Software-as-a-Service.


  Email List Validation''s developer surface includes pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Email List Validation Plans Pricing
  plan_count: 23
  slug: emaillistvalidation-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Email List Validation Domain Security
  slug: emaillistvalidation-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emaillistvalidation-com
tags:
- Email Verification
- Data Cleaning
- API Service
- Marketing Tools
- Software-as-a-Service
website: https://emaillistvalidation.com/
---
