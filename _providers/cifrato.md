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
- description: Cifrato provides an agentic accounting engine that automates invoice processing and integration with accounting software. Public API specifications are not available.
  name: Cifrato API
  slug: cifrato-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cifrato/llms/cifrato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cifrato-llms.txt
- group: other
  href: https://artifacts.apis.io/cifrato/hosts/cifrato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cifrato-hosts.yml
- group: other
  href: https://artifacts.apis.io/cifrato/vendors/cifrato-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cifrato-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cifrato.ai/trust-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cifrato
- group: auth
  href: https://artifacts.apis.io/cifrato/security/cifrato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cifrato-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cifrato.ai
- group: docs
  title: ''
  type: Documentation
  url: https://cifrato.ai/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cifrato.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cifrato.ai/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://cifrato.ai/blog
- group: operate
  title: ''
  type: Contact
  url: https://cifrato.ai/en/contact
created: '2026-12-13'
description: Cifrato provides an agentic accounting engine that automates the extraction, processing, and posting of purchase and sales invoices from Colombia’s tax authority (DIAN) to accounting software. It also handles documents, bank reconciliation, expense reports, and master data, offering integrations for various business types and supporting multilingual interfaces.
image: https://cifrato.ai/og/landing/es/home.jpg
layout: provider
modified: '2026-12-13'
name: Cifrato
nav: Providers
network: true
overview: 'Cifrato is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Automation, Finance, Software-as-a-Service, and Colombia.


  Cifrato''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cifrato Domain Security
  slug: cifrato-domain-security
  summary_line: TLSv1.3
slug: cifrato
tags:
- Accounting
- Automation
- Finance
- Software-as-a-Service
- Colombia
website: https://cifrato.ai
---
