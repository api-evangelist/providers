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
  band: agent-ready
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
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Localnord white‑label platform allowing agencies to manage Google Business Profile listings.
  name: Localnord API
  slug: localnord-api
- baseURL: https://app.localnord.io
  baseurl_source: declared
  description: 'Localnord API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Localnord API
  slug: localnord-io-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/localnord-io/plans/localnord-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localnord-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localnord-io/rules/localnord-io-rules.yml
  title: ''
  type: Spectral
  url: rules/localnord-io-rules.yml
- group: design
  href: https://artifacts.apis.io/localnord-io/vocabulary/localnord-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/localnord-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/localnord-io/conformance/localnord-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localnord-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/localnord-io/llms/localnord-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localnord-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/localnord-io/well-known/localnord-io-commercial-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/localnord-io-commercial-security.txt
- group: auth
  href: https://artifacts.apis.io/localnord-io/well-known/localnord-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/localnord-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/localnord-io/well-known/localnord-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localnord-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/localnord-io/hosts/localnord-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localnord-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/localnord-io/vendors/localnord-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localnord-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.localnord.io/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.localnord.io/en/privacy
- group: start
  title: ''
  type: Login
  url: https://app.localnord.io/auth/login
- group: auth
  href: https://artifacts.apis.io/localnord-io/security/localnord-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localnord-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.localnord.io/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.localnord.io/en/developers
- group: company
  title: ''
  type: Blog
  url: https://www.localnord.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.localnord.io/en/pricing
created: '2026-11-17'
description: Localnord provides a white‑label platform that enables agencies and freelancers to resell and manage Google Business Profile listings for their clients. The service automates audit, review collection, ranking tracking and reporting, allowing partners to keep the margin while delivering a turnkey local‑SEO business under their own brand.
image: https://www.localnord.io/api/og?title=Resell%20Google%20Business%20Profile%20management
layout: provider
modified: '2026-11-17'
name: Localnord
nav: Providers
network: true
overview: 'Localnord is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, White Label, Agency, and Google.


  The Localnord catalog on APIs.io includes 1 Spectral governance ruleset.


  Localnord''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Localnord Plans Pricing
  plan_count: 5
  slug: localnord-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Localnord API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: localnord-io-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 29.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localnord-io/localnord-io-2026-12-08T225124.png
security:
- kind: domain-security
  name: Localnord Domain Security
  slug: localnord-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: localnord-io
tags:
- Company
- SEO
- White Label
- Agency
- Google
website: https://www.localnord.io/en
---
