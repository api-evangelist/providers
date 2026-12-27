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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Atomic Agentic Access
  operation_count: 31
  slug: atomic-fi-agentic-access
  summary_line: 31 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Access Tokens API from Atomic — 2 operation(s) for access tokens.
  name: Atomic Access Tokens API
  slug: atomic-fi-access-tokens-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Company API from Atomic — 3 operation(s) for company.
  name: Atomic Company API
  slug: atomic-fi-company-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Data API from Atomic — 7 operation(s) for data.
  name: Atomic Data API
  slug: atomic-fi-data-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Linked Accounts API from Atomic — 2 operation(s) for linked accounts.
  name: Atomic Linked Accounts API
  slug: atomic-fi-linked-accounts-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The PayLink API from Atomic — 2 operation(s) for paylink.
  name: Atomic PayLink API
  slug: atomic-fi-paylink-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Secrets API from Atomic — 2 operation(s) for secrets.
  name: Atomic Secrets API
  slug: atomic-fi-secrets-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Tasks API from Atomic — 5 operation(s) for tasks.
  name: Atomic Tasks API
  slug: atomic-fi-tasks-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Users API from Atomic — 3 operation(s) for users.
  name: Atomic Users API
  slug: atomic-fi-users-api
- baseURL: https://api.atomicfi.com
  baseurl_source: declared
  description: The Webhooks API from Atomic — 2 operation(s) for webhooks.
  name: Atomic Webhooks API
  slug: atomic-fi-webhooks-api
artifact_total: 26
collections:
- collection_type: open
  name: Atomic Access Tokens API
  slug: open-atomic-fi-access-tokens-api
- collection_type: open
  name: Atomic Access Tokens Company API
  slug: open-atomic-fi-company-api
- collection_type: open
  name: Atomic Access Tokens Data API
  slug: open-atomic-fi-data-api
- collection_type: open
  name: Atomic Access Tokens Linked Accounts API
  slug: open-atomic-fi-linked-accounts-api
- collection_type: open
  name: Atomic Access Tokens PayLink API
  slug: open-atomic-fi-paylink-api
- collection_type: open
  name: Atomic Access Tokens Secrets API
  slug: open-atomic-fi-secrets-api
- collection_type: open
  name: Atomic Access Tokens Tasks API
  slug: open-atomic-fi-tasks-api
- collection_type: open
  name: Atomic Access Tokens Users API
  slug: open-atomic-fi-users-api
- collection_type: open
  name: Atomic Access Tokens Webhooks API
  slug: open-atomic-fi-webhooks-api
- collection_type: open
  name: Atomic API
  slug: open-atomic-fi
common:
- group: other
  href: https://artifacts.apis.io/atomic-fi/capabilities/atomic-fi-capability-edges.yml
  title: Atomic Business Capability Map
  type: CapabilityMap
  url: capabilities/atomic-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/atomic-fi/agentic-access/atomic-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atomic-fi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/atomic-fi/security/atomic-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-fi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atomic-fi/authentication/atomic-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atomic-fi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicfi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atomicfi
- group: company
  title: ''
  type: Website
  url: https://atomicfi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atomicfi.com
- group: commercial
  href: https://artifacts.apis.io/atomic-fi/plans/atomic-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atomic-fi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atomic-fi/rate-limits/atomic-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atomic-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atomic-fi/finops/atomic-fi-finops.yml
  title: ''
  type: FinOps
  url: finops/atomic-fi-finops.yml
created: '2026-07-01'
description: Atomic is a payroll and financial connectivity platform. Through user-permissioned access to payroll, HR, and merchant accounts, Atomic lets applications switch direct deposit, verify income and employment, retrieve payroll data, and update payment methods on file. The Transact SDK is an embedded, hosted front-end that drives these workflows on top of Atomic's backend REST API.
finops:
- has_sources: true
  method: generated
  name: Atomic Finops
  primary_unit: ''
  service_category: Financial Services
  slug: atomic-fi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atomic-fi.png
layout: provider
modified: '2026-07-01'
name: Atomic
nav: Providers
network: true
overview: 'Atomic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Access Tokens API, Company API, Data API, and 6 more. Tagged areas include Fintech, Payroll, Direct Deposit, Income Verification, and Employment Verification.


  The Atomic catalog on APIs.io includes 1 Spectral governance ruleset.


  Atomic''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Atomic Plans Pricing
  plan_count: 2
  slug: atomic-fi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Atomic Rate Limits
  slug: atomic-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Atomic API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: atomic-fi-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.2
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atomic-fi/atomic-fi-2026-07-25T201606.png
security:
- kind: authentication
  name: Atomic Authentication
  slug: atomic-fi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Atomic Domain Security
  slug: atomic-fi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: atomic-fi
tags:
- Fintech
- Payroll
- Direct Deposit
- Income Verification
- Employment Verification
- Financial Connectivity
- Embedded Finance
website: https://atomicfi.com
---
