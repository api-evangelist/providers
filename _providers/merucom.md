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
- description: Global payments API documented for developers
  name: Meru API
  slug: meru-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/merucom/llms/merucom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merucom-llms.txt
- group: other
  href: https://artifacts.apis.io/merucom/hosts/merucom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/merucom-hosts.yml
- group: other
  href: https://artifacts.apis.io/merucom/vendors/merucom-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/merucom-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmeru.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://getmeru.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmeru.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getmeru.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://getmeru.com/blog/
- group: auth
  href: https://artifacts.apis.io/merucom/security/merucom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merucom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmeru.com
created: '2026-12-21'
description: Meru is a fintech platform that offers a global dollar‑denominated account for users in Latin America, enabling them to receive payments, save, spend and transfer money easily. The service focuses on simplifying cross‑border financial transactions, providing a digital wallet, debit card integration, and tools for managing personal finances. Meru targets individuals and small businesses seeking affordable, fast, and secure ways to handle international payments without traditional banking barriers.
image: https://assets.getmeru.com/image/upload/v1769090417/Link-preview-img_2_abqyob.png
layout: provider
modified: '2026-12-21'
name: Meru
nav: Providers
network: true
overview: 'Meru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Banking, and Latin America.


  Meru''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Meru Domain Security
  slug: merucom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merucom
tags:
- Company
- Fintech
- Payments
- Banking
- Latin America
website: https://getmeru.com
---
