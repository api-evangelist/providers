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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/offdeal/llms/offdeal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offdeal-llms.txt
- group: other
  href: https://artifacts.apis.io/offdeal/hosts/offdeal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offdeal-hosts.yml
- group: other
  href: https://artifacts.apis.io/offdeal/vendors/offdeal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/offdeal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offdeal.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offdeal.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://offdeal.io/news/offdeal-series-a-funding-radical-ventures-2025
- group: other
  title: ''
  type: Leadership
  url: https://offdeal.io/team
- group: company
  title: ''
  type: Blog
  url: https://offdeal.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OffDeal
- group: auth
  href: https://artifacts.apis.io/offdeal/security/offdeal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offdeal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offdeal.io
- group: commercial
  href: https://artifacts.apis.io/offdeal/terms/offdeal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offdeal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offdeal/privacy/offdeal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offdeal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offdeal/eligibility/offdeal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offdeal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/offdeal/ai-preferences/offdeal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/offdeal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/offdeal/data-license/offdeal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/offdeal-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.offdeal.io/openapi.json
  - status: 404
    url: https://api.offdeal.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: OffDeal is an investment bank focused on helping small businesses sell and exit. The platform offers free valuations, dedicated banker consultations, and matches sellers with qualified buyers to achieve top sale prices. Backed by Radical Ventures, OffDeal provides advisory services, M&A guidance, and a streamlined process for business owners seeking liquidity.
image: https://assets.offdeal.io/landing_og_default_20260918.png
layout: provider
modified: '2026-10-29'
name: OffDeal
nav: Providers
network: true
overview: 'OffDeal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, M&A, Investment Bank, Small Business, and Advisory.


  OffDeal''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.46
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offdeal/offdeal-2026-11-03T140452.png
security:
- kind: domain-security
  name: OffDeal Domain Security
  slug: offdeal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: offdeal
tags:
- Company
- M&A
- Investment Bank
- Small Business
- Advisory
website: https://offdeal.io
---
