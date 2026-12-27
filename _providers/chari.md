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
- description: Public API not publicly documented
  name: Chari API
  slug: chari-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/chari/llms/chari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chari-llms.txt
- group: other
  href: https://artifacts.apis.io/chari/hosts/chari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chari-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chari.com/fr/legal/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chari.com/fr/legal/confidentialite
- group: company
  title: ''
  type: Blog
  url: https://chari.com/fr/blog
- group: auth
  href: https://artifacts.apis.io/chari/security/chari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chari.com
- group: docs
  title: ''
  type: Documentation
  url: https://chari.com/fr
created: '2026-12-13'
description: Chari is a Moroccan fintech company offering an electronic wallet app that enables users to recharge mobile phones, pay bills, transfer money instantly, and access a Visa card, all from a single mobile application. The platform supports multiple languages and provides services for individuals, merchants, and partners, aiming to simplify everyday financial transactions across Morocco.
image: https://chari.com/logo.png
layout: provider
modified: '2026-12-13'
name: Chari
nav: Providers
network: true
overview: 'Chari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Mobile Payments, Electronic Wallet, Morocco, and Financial Services.


  Chari''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - morocco
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Chari Domain Security
  slug: chari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chari
tags:
- Fintech
- Mobile Payments
- Electronic Wallet
- Morocco
- Financial Services
- Company
website: https://chari.com
---
