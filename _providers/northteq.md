---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/northteq/hosts/northteq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/northteq-hosts.yml
- group: build
  href: https://artifacts.apis.io/northteq/integrations/northteq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/northteq-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/northteq/security/northteq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northteq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northteq.com
- group: company
  title: ''
  type: Blog
  url: https://northteq.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://northteq.com/news/
- group: operate
  title: ''
  type: Support
  url: https://northteq.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northteq.com/privacy-policy-2023/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/northteq
coverage:
  checked: '2026-12-25'
  detail: Aurora is distributed as a Salesforce AppExchange managed package and Northteq's marketing pages name API capabilities ("API enabled for powerful integrations", "embeddable POS/API integrations", "developer friendly") but publish no first-party developer portal, no API reference, and no machine-readable spec; the integration surface lives inside Salesforce tenants rather than on a Northteq-hosted API.
  evidence:
  - status: 200
    url: https://northteq.com/aurora-los/
  - status: 200
    url: https://northteq.com/embedded-finance-equipment-finance/
  - status: 404
    url: https://northteq.com/developer
  - status: 404
    url: https://northteq.com/developers
  - status: 404
    url: https://northteq.com/docs
  - status: 404
    url: https://northteq.com/api-docs
  reason: marketplace-only
  state: gated
created: '2026-12-23'
description: Northteq is a software company that builds Aurora (aurôra), a Salesforce-native loan origination system for the equipment finance industry. Aurora covers end-to-end loan origination, automated decisioning, document generation, partner and borrower portals, intake by email or mobile upload, embeddable point-of-sale and API components for embedded finance, and an AI agent suite for application intake, KYB verification (powered by Middesk), financial spreading, and credit analytics. Northteq serves banks, independent lenders, and equipment finance brokers, and the Aurora platform is listed on the Salesforce AppExchange alongside the company's other Salesforce apps for the commercial lending and equipment finance industries.
image: https://northteq.com/wp-content/uploads/2022/04/logo-aurora.png
layout: provider
modified: '2026-12-25'
name: Northteq
nav: Providers
network: true
overview: 'Northteq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Loan Origination, Equipment Finance, Lending, Salesforce, and Fintech.


  Northteq''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: Northteq Plans Pricing
  plan_count: 0
  slug: northteq-plans-pricing
random_paper: 5
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Northteq Domain Security
  slug: northteq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: northteq
tags:
- Loan Origination
- Equipment Finance
- Lending
- Salesforce
- Fintech
- Embedded Finance
- AI Agents
- Commercial Lending
website: https://northteq.com
---
