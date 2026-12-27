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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/send-burg-com/plans/send-burg-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/send-burg-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://send-burg.com/security
- group: agent
  href: https://artifacts.apis.io/send-burg-com/llms/send-burg-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/send-burg-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/send-burg-com/well-known/send-burg-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/send-burg-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/send-burg-com/hosts/send-burg-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/send-burg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/send-burg-com/vendors/send-burg-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/send-burg-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://send-burg.com/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://app.send-burg.com/status
- group: auth
  title: ''
  type: Security
  url: https://send-burg.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://send-burg.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://send-burg.com/b2b-contact-database/media
- group: auth
  href: https://artifacts.apis.io/send-burg-com/security/send-burg-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/send-burg-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/send-burg-com/security/send-burg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/send-burg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://send-burg.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://send-burg.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://send-burg.com/blog
- group: operate
  title: ''
  type: Support
  url: https://send-burg.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.send-burg.com/openapi.json
  - status: 401
    url: https://app.send-burg.com/mcp
  - status: 200
    url: https://send-burg.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Sendburg is a B2B contact intelligence platform offering over 250M verified contacts, AI‑enhanced company briefings, real‑time buying signals, and tech‑stack filters. It provides free access to 10,000 contacts monthly and paid plans starting at $35/month, targeting sales and marketing teams seeking accurate, GDPR‑compliant data across 40+ countries.
image: https://send-burg.com/og-image.png
layout: provider
modified: '2026-11-24'
name: Sendburg
nav: Providers
network: true
overview: 'Sendburg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Contact-Intelligence, Data Platform, Artificial Intelligence, and Sales Enablement.


  Sendburg''s developer surface includes pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: Sendburg Plans Pricing
  plan_count: 3
  slug: send-burg-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 22.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sendburg Domain Security
  slug: send-burg-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sendburg Trust Center
  slug: send-burg-com-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: send-burg-com
tags:
- B2B
- Contact-Intelligence
- Data Platform
- Artificial Intelligence
- Sales Enablement
website: https://send-burg.com/
---
