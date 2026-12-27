---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/constrafor/plans/constrafor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/constrafor-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/constrafor/hosts/constrafor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/constrafor-hosts.yml
- group: other
  href: https://artifacts.apis.io/constrafor/vendors/constrafor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/constrafor-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.constrafor.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.constrafor.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.constrafor.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.constrafor.com/knowledge/getting-started
- group: auth
  href: https://artifacts.apis.io/constrafor/security/constrafor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constrafor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.constrafor.com/
- group: commercial
  href: https://artifacts.apis.io/constrafor/terms/constrafor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/constrafor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/constrafor/privacy/constrafor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/constrafor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/constrafor/eligibility/constrafor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/constrafor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/constrafor/ai-preferences/constrafor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/constrafor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/constrafor/data-license/constrafor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/constrafor-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite probing known hosts and documentation pages.
  evidence:
  - status: 404
    url: https://api.constrafor.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Constrafor provides a construction‑focused platform that streamlines payments, risk management, and back‑office operations for general contractors and subcontractors. Their SaaS suite includes early‑pay financing, contract management, invoicing, and compliance tools, helping firms accelerate cash flow and reduce administrative overhead while ensuring regulatory adherence.
layout: provider
modified: '2026-10-10'
name: Constrafor
nav: Providers
network: true
overview: 'Constrafor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Fintech, Software-as-a-Service, Payments, and Risk Management.


  Constrafor''s developer surface includes pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: Constrafor Plans Pricing
  plan_count: 7
  slug: constrafor-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 19.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/constrafor/constrafor-2026-11-03T125147.png
security:
- kind: domain-security
  name: Constrafor Domain Security
  slug: constrafor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: constrafor
tags:
- Construction
- Fintech
- Software-as-a-Service
- Payments
- Risk Management
- Company
website: https://www.constrafor.com/
---
