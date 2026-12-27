---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Caraway Home e-commerce platform
  name: Caraway Home API
  slug: caraway-home-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/caraway-home/llms/caraway-home-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caraway-home-llms.txt
- group: agent
  href: https://artifacts.apis.io/caraway-home/well-known/caraway-home-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caraway-home-well-known.yml
- group: other
  href: https://artifacts.apis.io/caraway-home/hosts/caraway-home-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caraway-home-hosts.yml
- group: other
  href: https://artifacts.apis.io/caraway-home/vendors/caraway-home-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caraway-home-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carawayhome.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.carawayhome.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carawayhome.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://carawayhome.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carawayhome
- group: auth
  href: https://artifacts.apis.io/caraway-home/security/caraway-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caraway-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carawayhome.com
- group: commercial
  href: https://artifacts.apis.io/caraway-home/terms/caraway-home-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/caraway-home-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/caraway-home/privacy/caraway-home-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caraway-home-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caraway-home/eligibility/caraway-home-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/caraway-home-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/caraway-home/ai-preferences/caraway-home-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/caraway-home-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/caraway-home/data-license/caraway-home-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/caraway-home-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered despite probing known hosts.
  evidence:
  - status: 404
    url: https://carawayhome.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Caraway Home creates non‑stick ceramic cookware, bakeware, and home goods with a focus on sustainability and PFAS‑free materials. Their e‑commerce platform offers free shipping, a 30‑day trial, and a health‑conscious kitchen experience. The online store features a wide selection of durable pots, pans, and accessories designed with modern aesthetics, backed by over 180,000 five‑star reviews and a commitment to quality and environmental responsibility.
layout: provider
modified: '2026-10-06'
name: Caraway Home
nav: Providers
network: true
overview: 'Caraway Home is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cookware, Home Goods, Sustainable, and E-Commerce.


  Caraway Home''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caraway-home/caraway-home-2026-11-03T123253.png
security:
- kind: domain-security
  name: Caraway Home Domain Security
  slug: caraway-home-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caraway-home
tags:
- Company
- Cookware
- Home Goods
- Sustainable
- E-Commerce
website: https://carawayhome.com
---
