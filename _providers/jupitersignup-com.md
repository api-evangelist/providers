---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/jupitersignup-com/plans/jupitersignup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupitersignup-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jupitersignup-com/llms/jupitersignup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jupitersignup-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jupitersignup-com/well-known/jupitersignup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jupitersignup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jupitersignup-com/hosts/jupitersignup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jupitersignup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jupitersignup-com/vendors/jupitersignup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jupitersignup-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jupitersignup.com/login
- group: auth
  href: https://artifacts.apis.io/jupitersignup-com/security/jupitersignup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupitersignup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jupitersignup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jupitersignup.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://jupitersignup.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://jupitersignup.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jupitersignup.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jupitersignup.com/privacy
- group: company
  title: ''
  type: About
  url: https://jupitersignup.com/about
coverage:
  checked: '2026-11-13'
  detail: Developer docs list REST endpoints but no OpenAPI or other machine‑readable contract is provided.
  evidence:
  - status: 200
    url: https://jupitersignup.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Jupiter Signup, built by PerfSpot LLC, offers an AI‑driven signup form service. Users describe their event, class, or fundraiser in plain language and the platform generates a complete registration page with payment integration (Stripe, Venmo, Zelle, etc.). It supports free RSVPs, paid classes, camps, workshops, and custom add‑ons, handling discounts, waitlists, and deadlines. The service is free to start with a 1% card processing fee, no monthly subscription, and provides developer documentation for API and MCP integration.
image: https://jupitersignup.com/static/og-default.png
layout: provider
modified: '2026-11-13'
name: Jupiter Signup
nav: Providers
network: true
overview: 'Jupiter Signup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Forms, Event Management, Payments, and Artificial Intelligence.


  Jupiter Signup''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: Jupiter Signup Plans Pricing
  plan_count: 2
  slug: jupitersignup-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jupitersignup-com/jupitersignup-com-2026-12-08T222139.png
security:
- kind: domain-security
  name: Jupiter Signup Domain Security
  slug: jupitersignup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jupitersignup-com
tags:
- Software-as-a-Service
- Forms
- Event Management
- Payments
- Artificial Intelligence
website: https://jupitersignup.com/
---
