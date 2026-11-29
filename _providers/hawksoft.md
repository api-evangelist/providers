---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: HawkSoft Agentic Access
  operation_count: 9
  slug: hawksoft-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://integration.hawksoft.app
  baseurl_source: declared
  description: Agencies and their offices
  name: HawkSoft Agencies API
  slug: hawksoft-agencies-api
- baseURL: https://integration.hawksoft.app
  baseurl_source: declared
  description: File attachments on client records
  name: HawkSoft Attachments API
  slug: hawksoft-attachments-api
- baseURL: https://integration.hawksoft.app
  baseurl_source: declared
  description: Client records including contacts, policies, coverages, vehicles, and drivers
  name: HawkSoft Clients API
  slug: hawksoft-clients-api
- baseURL: https://integration.hawksoft.app
  baseurl_source: declared
  description: Write-back activity log notes
  name: HawkSoft Log Entries API
  slug: hawksoft-log-entries-api
- baseURL: https://integration.hawksoft.app
  baseurl_source: declared
  description: Payment receipts on client records
  name: HawkSoft Receipts API
  slug: hawksoft-receipts-api
artifact_total: 17
collections:
- collection_type: open
  name: HawkSoft Partner Agencies API
  slug: open-hawksoft-agencies-api
- collection_type: open
  name: HawkSoft Partner Agencies Attachments API
  slug: open-hawksoft-attachments-api
- collection_type: open
  name: HawkSoft Partner Agencies Clients API
  slug: open-hawksoft-clients-api
- collection_type: open
  name: HawkSoft Partner Agencies Log Entries API
  slug: open-hawksoft-log-entries-api
- collection_type: open
  name: HawkSoft Partner Agencies Receipts API
  slug: open-hawksoft-receipts-api
common:
- group: other
  href: https://artifacts.apis.io/hawksoft/capabilities/hawksoft-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/hawksoft-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hawksoft/agentic-access/hawksoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hawksoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hawksoft/security/hawksoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawksoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hawksoft/authentication/hawksoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hawksoft-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hawksoft.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hawksoft-inc-
- group: docs
  title: ''
  type: Documentation
  url: https://partner.hawksoft.app/
- group: start
  title: ''
  type: SignUp
  url: https://www.hawksoft.com/about/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hawksoft.com/terms/api/
- group: company
  title: ''
  type: Blog
  url: https://blog.hawksoft.com/
- group: commercial
  href: https://artifacts.apis.io/hawksoft/plans/hawksoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hawksoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hawksoft/rate-limits/hawksoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hawksoft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hawksoft/finops/hawksoft-finops.yml
  title: ''
  type: FinOps
  url: finops/hawksoft-finops.yml
- group: commercial
  href: https://artifacts.apis.io/hawksoft/terms/hawksoft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hawksoft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hawksoft/eligibility/hawksoft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hawksoft-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hawksoft/data-license/hawksoft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hawksoft-data-license.yml
created: '2026-07-10'
description: HawkSoft is an insurance agency management system (AMS) for independent property and casualty agencies, covering client management, policy tracking, documentation, accounting, and workflow automation. HawkSoft operates a gated Partner API program that lets vetted third-party technology vendors and agencies read agency, office, client, contact, policy, coverage, vehicle, driver, and log data, and (with 2-way integration) write activities back into HawkSoft as log notes, attachments, and payment receipts. The Partner API documentation is publicly readable at partner.hawksoft.app, but credentials are issued only to approved API Partners, and an agency must opt in to share its data. Endpoints are versioned (V1.8 and V3.0, with V3.0 built on the HawkSoft 6 cloud data model).
finops:
- has_sources: true
  method: generated
  name: HawkSoft Finops
  primary_unit: ''
  service_category: Insurance Software
  slug: hawksoft-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hawksoft.png
layout: provider
modified: '2026-07-10'
name: HawkSoft
nav: Providers
network: true
overview: 'HawkSoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agencies API, Attachments API, Clients API, and 2 more. Tagged areas include Insurance, Agency Management System, AMS, Insurtech, and Property and Casualty.


  The HawkSoft catalog on APIs.io includes 1 Spectral governance ruleset.


  HawkSoft''s developer surface includes authentication, documentation, signup flow, engineering blog, and 12 more developer resources.'
plans:
- name: HawkSoft Plans Pricing
  plan_count: 2
  slug: hawksoft-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: HawkSoft Rate Limits
  slug: hawksoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: HawkSoft API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: hawksoft-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 16.6
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hawksoft/hawksoft-2026-07-25T220807.png
security:
- kind: authentication
  name: HawkSoft Authentication
  slug: hawksoft-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HawkSoft Domain Security
  slug: hawksoft-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hawksoft
tags:
- Insurance
- Agency Management System
- AMS
- Insurtech
- Property and Casualty
- Partner API
- Gated API
website: https://www.hawksoft.com
---
