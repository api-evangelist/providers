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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ecbocloak provides a luggage storage platform allowing users to store and retrieve items securely.
  name: Ecbocloak API
  slug: ecbocloak-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ecbocloak/plans/ecbocloak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecbocloak-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ecbocloak/llms/ecbocloak-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecbocloak-llms.txt
- group: auth
  href: https://artifacts.apis.io/ecbocloak/well-known/ecbocloak-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ecbocloak-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ecbocloak/well-known/ecbocloak-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecbocloak-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloak.ecbo.io/en/terms
- group: operate
  title: ''
  type: Support
  url: https://help.ecbo.io/ja/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloak.ecbo.io/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://help.ecbo.io/
- group: other
  href: https://artifacts.apis.io/ecbocloak/hosts/ecbocloak-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ecbocloak-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecbocloak/vendors/ecbocloak-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ecbocloak-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecbocloak/security/ecbocloak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecbocloak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloak.ecbo.io/en
coverage:
  checked: '2026-12-21'
  detail: Docs are served via a JavaScript-rendered site, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://help.ecbo.io/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: 'Ecbocloak is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cloak.ecbo.io/ogp.png
layout: provider
modified: '2026-12-01'
name: Ecbocloak
nav: Providers
network: true
overview: 'Ecbocloak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Luggage Storage and Insurance.


  Ecbocloak''s developer surface includes support, documentation, and 10 more developer resources.'
plans:
- name: Ecbocloak Plans Pricing
  plan_count: 2
  slug: ecbocloak-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 16.6
      score: 13.7
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.4
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ecbocloak Domain Security
  slug: ecbocloak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ecbocloak
tags:
- Luggage Storage
- Insurance
website: https://cloak.ecbo.io/en
---
