---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Company data API from Statsnet — 16 operation(s) for company data.
  name: Statsnet Company data API
  slug: statsnet-co-company-data-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Company profile API from Statsnet — 10 operation(s) for company profile.
  name: Statsnet Company profile API
  slug: statsnet-co-company-profile-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Contacts API from Statsnet — 2 operation(s) for contacts.
  name: Statsnet Contacts API
  slug: statsnet-co-contacts-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Contracts API from Statsnet — 5 operation(s) for contracts.
  name: Statsnet Contracts API
  slug: statsnet-co-contracts-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Export API from Statsnet — 1 operation(s) for export.
  name: Statsnet Export API
  slug: statsnet-co-export-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Individuals API from Statsnet — 1 operation(s) for individuals.
  name: Statsnet Individuals API
  slug: statsnet-co-individuals-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Reference API from Statsnet — 1 operation(s) for reference.
  name: Statsnet Reference API
  slug: statsnet-co-reference-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Relations API from Statsnet — 3 operation(s) for relations.
  name: Statsnet Relations API
  slug: statsnet-co-relations-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: The Search API from Statsnet — 1 operation(s) for search.
  name: Statsnet Search API
  slug: statsnet-co-search-api
- baseURL: https://statsnet.co/api/v1
  baseurl_source: declared
  description: US Secretary-of-State registrations, UCC liens, permits, licenses and watchlist screening for US companies (all 50 states + DC, PR, USVI). Non-US companies return empty lists.
  name: Statsnet US registry API
  slug: statsnet-co-us-registry-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/statsnet-co/capabilities/statsnet-co-capability-edges.yml
  title: Statsnet Business Capability Map
  type: CapabilityMap
  url: capabilities/statsnet-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/statsnet-co/plans/statsnet-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statsnet-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statsnet-co/data-model/statsnet-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statsnet-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/statsnet-co/authentication/statsnet-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statsnet-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/statsnet-co/errors/statsnet-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statsnet-co-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/statsnet-co/llms/statsnet-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statsnet-co-llms.txt
- group: other
  href: https://artifacts.apis.io/statsnet-co/hosts/statsnet-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statsnet-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/statsnet-co/vendors/statsnet-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statsnet-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/statsnet-co/security/statsnet-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statsnet-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statsnet.co/
- group: docs
  title: ''
  type: APIReference
  url: https://statsnet.co/en/docs/reference
- group: docs
  title: ''
  type: Documentation
  url: https://statsnet.co/en/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://statsnet.co/en/docs/overview/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://statsnet.co/en/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statsnet.co/en/policy
- group: operate
  title: ''
  type: Support
  url: https://statsnet.co/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statsnet.co/en/terms
created: '2026-11-25'
description: Statsnet provides a global company search and business verification platform, offering APIs that deliver due‑diligence data, risk factor assessments, and corporate information for businesses worldwide. Their services include company data lookup, KYB verification, UCC liens, and various compliance checks, enabling partners to integrate reliable business intelligence into their applications.
image: https://statsnet.co/images/og-default.png
layout: provider
modified: '2026-11-25'
name: Statsnet
nav: Providers
network: true
overview: 'Statsnet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Company data API, Company profile API, Contacts API, and 7 more. Tagged areas include Company, Business Verification, Data, and Risk Assessment.


  Statsnet''s developer surface includes authentication, API reference, documentation, getting-started guide, pricing, support, and 11 more developer resources.'
plans:
- name: Statsnet Plans Pricing
  plan_count: 4
  slug: statsnet-co-plans-pricing
random_paper: 21
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 59.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Statsnet Authentication
  slug: statsnet-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Statsnet Domain Security
  slug: statsnet-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: statsnet-co
tags:
- Company
- Business Verification
- Data
- Risk Assessment
website: https://statsnet.co/
---
