---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Coterie Insurance Agentic Access
  operation_count: 13
  slug: coterie-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Commercial applications describing the insured business.
  name: Coterie Insurance Applications API
  slug: coterie-applications-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Policy documents and proposals.
  name: Coterie Insurance Documents API
  slug: coterie-documents-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Industry / NAICS classification lookup.
  name: Coterie Insurance Industry API
  slug: coterie-industry-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Binding and issuing policies from bindable quotes.
  name: Coterie Insurance Policies API
  slug: coterie-policies-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Rated, bindable quotes and underwriting questions.
  name: Coterie Insurance Quotes API
  slug: coterie-quotes-api
- baseURL: https://api.coterieinsurance.com/v1
  baseurl_source: declared
  description: Webhook subscription management.
  name: Coterie Insurance Webhooks API
  slug: coterie-webhooks-api
artifact_total: 21
collections:
- collection_type: open
  name: Coterie Commercial Insurance Applications API
  slug: open-coterie-applications-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Documents API
  slug: open-coterie-documents-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Industry API
  slug: open-coterie-industry-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Policies API
  slug: open-coterie-policies-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Quotes API
  slug: open-coterie-quotes-api
- collection_type: open
  name: Coterie Commercial Insurance Applications Webhooks API
  slug: open-coterie-webhooks-api
- collection_type: open
  name: Coterie Commercial Insurance API
  slug: open-coterie
common:
- group: other
  href: https://artifacts.apis.io/coterie/capabilities/coterie-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/coterie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coterie/agentic-access/coterie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coterie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coterie/security/coterie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coterie-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coterie/authentication/coterie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coterie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coterie/scopes/coterie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coterie-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoterieInsure
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coterieinsurance
- group: company
  title: ''
  type: Website
  url: https://coterieinsurance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coterieinsurance.com/
- group: commercial
  href: https://artifacts.apis.io/coterie/plans/coterie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coterie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coterie/rate-limits/coterie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coterie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coterie/finops/coterie-finops.yml
  title: ''
  type: FinOps
  url: finops/coterie-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coterieinsurance.com/feed
created: '2026-06-25'
description: Coterie Insurance is a technology-first commercial insurance provider for small businesses, offering Business Owners Policy (BOP), General Liability (GL), Professional Liability (PL), and Workers' Compensation (WC). Its REST API lets appointed agents and digital partners build applications, generate bindable quotes, bind and issue policies, look up industry/NAICS classifications, retrieve policy documents, and subscribe to webhooks for an embedded small-business insurance experience.
finops:
- has_sources: true
  method: generated
  name: Coterie Insurance Finops
  primary_unit: ''
  service_category: Insurance
  slug: coterie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coterie.png
layout: provider
modified: '2026-06-25'
name: Coterie Insurance
nav: Providers
network: true
overview: 'Coterie Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Documents API, Industry API, and 3 more. Tagged areas include Insurance, Commercial Insurance, Small Business, Embedded Insurance, and Insurtech.


  The Coterie Insurance catalog on APIs.io includes 1 Spectral governance ruleset.


  Coterie Insurance''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Coterie Insurance Plans Pricing
  plan_count: 2
  slug: coterie-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Coterie Insurance Rate Limits
  slug: coterie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Coterie Insurance API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: coterie-rules
scopes:
- name: Coterie Insurance Scopes
  scope_count: 0
  slug: coterie-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 16.6
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coterie/coterie-2026-07-25T210459.png
security:
- kind: authentication
  name: Coterie Insurance Authentication
  slug: coterie-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Coterie Insurance Domain Security
  slug: coterie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coterie
tags:
- Insurance
- Commercial Insurance
- Small Business
- Embedded Insurance
- Insurtech
website: https://coterieinsurance.com/
---
