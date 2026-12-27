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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/faxify-com/plans/faxify-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faxify-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/faxify-com/llms/faxify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/faxify-com/well-known/faxify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxify-com/hosts/faxify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxify-com/vendors/faxify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxify-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/faxify-com/packages/faxify-com-packages.yml
  title: ''
  type: SDKs
  url: packages/faxify-com-packages.yml
- group: build
  href: https://artifacts.apis.io/faxify-com/packages/faxify-com-packages.yml
  title: ''
  type: Packages
  url: packages/faxify-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.faxify.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faxify.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.faxify.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/faxify-com/security/faxify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxify.com/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages return JavaScript-rendered HTML shells with no machine-readable spec.
  evidence:
  - status: 404
    url: https://api.faxify.com/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: 'About Faxify by Const Agility, LLC (Texas, USA): who we are, what the product does, how support works, and our approach to security. Faxify provides an online fax service allowing users to send and receive faxes via web, iOS, Android, and email, offering dedicated fax numbers, secure cloud storage, and integration APIs for developers. Founded in November 2021, we focus on simplicity, reliability, and compliance with privacy standards.'
image: https://www.faxify.com/og-image.png
layout: provider
modified: '2026-11-07'
name: Const Agility, LLC
nav: Providers
network: true
overview: 'Const Agility, LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fax, Online Fax Service, Mobile App, and Subscription.


  Const Agility, LLC''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Const Agility, LLC Plans Pricing
  plan_count: 7
  slug: faxify-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Const Agility, LLC Domain Security
  slug: faxify-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faxify-com
tags:
- Fax
- Online Fax Service
- Mobile App
- Subscription
website: https://faxify.com/
---
