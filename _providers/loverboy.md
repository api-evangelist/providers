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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Loverboy, discovered at https://drinkloverboy.com/api/graphql
  name: Loverboy GraphQL API
  slug: loverboy-graphql-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/loverboy/llms/loverboy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loverboy-llms.txt
- group: agent
  href: https://artifacts.apis.io/loverboy/well-known/loverboy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loverboy-well-known.yml
- group: other
  href: https://artifacts.apis.io/loverboy/hosts/loverboy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loverboy-hosts.yml
- group: other
  href: https://artifacts.apis.io/loverboy/vendors/loverboy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loverboy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkloverboy.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkloverboy.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://drinkloverboy.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://drinkloverboy.com/account/login
- group: auth
  href: https://artifacts.apis.io/loverboy/security/loverboy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loverboy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loverboy/security/loverboy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loverboy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkloverboy.com
created: '2026-12-06'
description: 'Loverboy is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.shopify.com/s/files/1/0469/9894/5945/files/Loverboy_Logo.png?v=1689209204
layout: provider
modified: '2026-12-06'
name: Loverboy Inc.
nav: Providers
network: true
overview: Loverboy Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Alcoholic Beverages, Ready‑to‑Serve Cocktails, and Sparkling Hard Teas.
random_paper: 2
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 12.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loverboy/loverboy-2026-12-08T225418.png
security:
- kind: domain-security
  name: Loverboy Inc. Domain Security
  slug: loverboy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Loverboy Inc. Vulnerability Disclosure
  slug: loverboy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loverboy
tags:
- Alcoholic Beverages
- Ready‑to‑Serve Cocktails
- Sparkling Hard Teas
website: https://drinkloverboy.com
---
