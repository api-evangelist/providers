---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - '{''url'': ''https://www.icemortgagetechnology.com/'', ''status'': 302, ''note'': ''declared website redirects to https://mortgagetech.ice.com/index — a different registrable domain (icemortgagetechnology.com -> ice.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Encompass Agentic Access
  operation_count: 43
  slug: encompass-agentic-access
  summary_line: 43 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: OAuth 2.0 token issuance.
  name: Encompass Authentication API
  slug: encompass-authentication-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Borrower/co-borrower application entities within a loan (modeled).
  name: Encompass Borrower Pairs API
  slug: encompass-borrower-pairs-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Underwriting, preliminary, and post-closing conditions (modeled).
  name: Encompass Conditions API
  slug: encompass-conditions-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Borrower (consumer) and business contacts (modeled).
  name: Encompass Contacts API
  slug: encompass-contacts-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Documents and attachments in a loan's eFolder.
  name: Encompass eFolder API
  slug: encompass-efolder-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Create, read, update, and delete Encompass loan files and loan data.
  name: Encompass Loan Management API
  slug: encompass-loan-management-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Search loans and loan fields across the pipeline with cursor pagination.
  name: Encompass Loan Pipeline API
  slug: encompass-loan-pipeline-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Loan workflow milestones and associates (modeled).
  name: Encompass Milestones API
  slug: encompass-milestones-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Internal Encompass user administration (modeled).
  name: Encompass Users API
  slug: encompass-users-api
- baseURL: https://api.elliemae.com
  baseurl_source: declared
  description: Event subscriptions, resources, events, and custom auth functions.
  name: Encompass Webhooks API
  slug: encompass-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Encompass Developer Connect Authentication API
  slug: open-encompass-authentication-api
- collection_type: open
  name: Encompass Developer Connect Authentication Borrower Pairs API
  slug: open-encompass-borrower-pairs-api
- collection_type: open
  name: Encompass Developer Connect Authentication Conditions API
  slug: open-encompass-conditions-api
- collection_type: open
  name: Encompass Developer Connect Authentication Contacts API
  slug: open-encompass-contacts-api
- collection_type: open
  name: Encompass Developer Connect Authentication eFolder API
  slug: open-encompass-efolder-api
- collection_type: open
  name: Encompass Developer Connect Authentication Loan Management API
  slug: open-encompass-loan-management-api
- collection_type: open
  name: Encompass Developer Connect Authentication Loan Pipeline API
  slug: open-encompass-loan-pipeline-api
- collection_type: open
  name: Encompass Developer Connect Authentication Milestones API
  slug: open-encompass-milestones-api
- collection_type: open
  name: Encompass Developer Connect Authentication Users API
  slug: open-encompass-users-api
- collection_type: open
  name: Encompass Developer Connect Authentication Webhooks API
  slug: open-encompass-webhooks-api
- collection_type: open
  name: Encompass Developer Connect API
  slug: open-encompass
common:
- group: other
  href: https://artifacts.apis.io/encompass/capabilities/encompass-capability-edges.yml
  title: Encompass Business Capability Map
  type: CapabilityMap
  url: capabilities/encompass-capability-edges.yml
- group: other
  title: Intercontinental Exchange
  type: ParentCompany
  url: https://apis.io/providers/intercontinental-exchange/
- group: agent
  href: https://artifacts.apis.io/encompass/agentic-access/encompass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/encompass-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/encompass/security/encompass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encompass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/encompass/authentication/encompass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/encompass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/encompass/scopes/encompass-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/encompass-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-evangelist/encompass-developer-connect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/ice-mortgage-technology/
- group: company
  title: ''
  type: Website
  url: https://www.icemortgagetechnology.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.icemortgagetechnology.com/developer-connect/docs/welcome
- group: commercial
  href: https://artifacts.apis.io/encompass/plans/encompass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/encompass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/encompass/rate-limits/encompass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/encompass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/encompass/finops/encompass-finops.yml
  title: ''
  type: FinOps
  url: finops/encompass-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.icemortgagetechnology.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ICEMortgageTechnology
- group: company
  title: ''
  type: Blog
  url: https://developer.icemortgagetechnology.com/developer-connect/docs/blogs
created: '2026-07-04'
description: Encompass is the dominant mortgage loan origination system (LOS), a product of ICE Mortgage Technology (formerly Ellie Mae, acquired by Intercontinental Exchange / ICE in 2020). Its developer program, Encompass Developer Connect, exposes REST APIs that let partners and lenders configure, customize, and administer loan information and resources programmatically - loan manufacturing, loan pipeline, borrower pairs, contacts, eFolder documents and attachments, milestones, conditions, users, product and pricing, and event webhooks. Access is partner/tenant-gated (OAuth 2.0 credentials issued per Encompass instance by a super administrator), but the API reference is publicly documented at developer.icemortgagetechnology.com.
finops:
- has_sources: true
  method: generated
  name: Encompass Finops
  primary_unit: ''
  service_category: Software as a Service - Mortgage Loan Origination
  slug: encompass-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/encompass.png
layout: provider
modified: '2026-07-04'
name: Encompass
nav: Providers
network: true
overview: 'Encompass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Borrower Pairs API, Conditions API, and 7 more. Tagged areas include Mortgage, Loan Origination, LOS, Fintech, and ICE Mortgage Technology.


  The Encompass catalog on APIs.io includes 1 Spectral governance ruleset.


  Encompass'' developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Encompass Plans Pricing
  plan_count: 2
  slug: encompass-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: Encompass Rate Limits
  slug: encompass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Encompass API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: encompass-rules
scopes:
- name: Encompass Scopes
  scope_count: 1
  slug: encompass-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.1
    developer_ergonomics: 33.7
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/encompass/encompass-2026-07-25T213304.png
security:
- kind: authentication
  name: Encompass Authentication
  slug: encompass-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Encompass Domain Security
  slug: encompass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: encompass
tags:
- Mortgage
- Loan Origination
- LOS
- Fintech
- ICE Mortgage Technology
- Ellie Mae
- Lending
website: https://www.icemortgagetechnology.com/
---
