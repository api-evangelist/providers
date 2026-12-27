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
    event_surface_described: documented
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/topmessage-com/plans/topmessage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topmessage-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/topmessage-com/well-known/topmessage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topmessage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/topmessage-com/hosts/topmessage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/topmessage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/topmessage-com/vendors/topmessage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/topmessage-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://topmessage.com/webhooks
- group: start
  title: ''
  type: Login
  url: https://app.topmessage.com/log-in
- group: auth
  href: https://artifacts.apis.io/topmessage-com/security/topmessage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topmessage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://topmessage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://topmessage.com/documentation-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://topmessage.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://topmessage.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://topmessage.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://topmessage.com/privacy-policy
coverage:
  checked: '2026-11-27'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.topmessage.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TopMessage provides a secure and efficient business messaging platform that enables multi‑channel campaigns, AI‑driven agentic interactions, and unified messaging APIs. It serves industries such as healthcare, hospitality, e‑commerce, and real‑estate, offering features like contacts management, branded senders, dynamic templates, and user verification. The service includes a developer portal, pricing plans, and extensive documentation for sending and retrieving messages via a RESTful API.
layout: provider
modified: '2026-11-26'
name: TopMessage
nav: Providers
network: true
overview: 'TopMessage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Messaging, Business, Artificial Intelligence, Multi-Channel, and Healthcare.


  TopMessage''s developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: TopMessage Plans Pricing
  plan_count: 3
  slug: topmessage-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 7.1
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TopMessage Domain Security
  slug: topmessage-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: topmessage-com
tags:
- Messaging
- Business
- Artificial Intelligence
- Multi-Channel
- Healthcare
- Hospitality
website: https://topmessage.com/
---
