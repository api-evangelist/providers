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
- description: Recruiting marketplace API (no public documentation found)
  name: Bountyjobs API
  slug: bountyjobs-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bountyjobs/hosts/bountyjobs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bountyjobs-hosts.yml
- group: other
  href: https://artifacts.apis.io/bountyjobs/vendors/bountyjobs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bountyjobs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bountyjobs.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bountyjobs.com/privacy-policy?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://blog.bountyjobs.com/?hsLang=en
- group: auth
  href: https://artifacts.apis.io/bountyjobs/security/bountyjobs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bountyjobs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bountyjobs.com
- group: commercial
  href: https://artifacts.apis.io/bountyjobs/terms/bountyjobs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bountyjobs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bountyjobs/privacy/bountyjobs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bountyjobs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bountyjobs/eligibility/bountyjobs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bountyjobs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bountyjobs/ai-preferences/bountyjobs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bountyjobs-ai-preferences.yml
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.bountyjobs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: BountyJobs is a recruiting marketplace and extended workforce platform that connects employers with over 14,000 vetted search firms, independent recruiters, and provides a purpose‑built Vendor Management System (VMS). It offers solutions for recruiting, contracting, SOW projects, and contingent talent, with integrated analytics, compliance, and a single‑contract, single‑invoice workflow for both employers and agencies.
layout: provider
modified: '2026-10-03'
name: Bountyjobs
nav: Providers
network: true
overview: 'Bountyjobs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting Marketplace, Extended Workforce, Vendor Management, Staffing Platform, and Recruiter Network.


  Bountyjobs'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bountyjobs/bountyjobs-2026-11-03T122400.png
security:
- kind: domain-security
  name: Bountyjobs Domain Security
  slug: bountyjobs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bountyjobs
tags:
- Recruiting Marketplace
- Extended Workforce
- Vendor Management
- Staffing Platform
- Recruiter Network
website: https://bountyjobs.com
---
