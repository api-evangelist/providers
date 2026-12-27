---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.omniaauto.ca
  baseurl_source: declared
  description: Canadian Vehicle Listings REST API
  name: OmniaAuto API
  slug: omniaauto-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/omniaauto-ca/plans/omniaauto-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omniaauto-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/omniaauto-ca/conformance/omniaauto-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omniaauto-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omniaauto-ca/llms/omniaauto-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omniaauto-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/omniaauto-ca/well-known/omniaauto-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omniaauto-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/omniaauto-ca/hosts/omniaauto-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omniaauto-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/omniaauto-ca/vendors/omniaauto-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omniaauto-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omniaauto.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omniaauto.ca/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://omniaauto.ca/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://omniaauto.ca/docs
- group: auth
  href: https://artifacts.apis.io/omniaauto-ca/security/omniaauto-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omniaauto-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omniaauto.ca/
- group: commercial
  href: https://artifacts.apis.io/omniaauto-ca/terms/omniaauto-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omniaauto-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omniaauto-ca/privacy/omniaauto-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omniaauto-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omniaauto-ca/eligibility/omniaauto-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omniaauto-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/omniaauto-ca/ai-preferences/omniaauto-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/omniaauto-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/omniaauto-ca/data-license/omniaauto-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/omniaauto-ca-data-license.yml
created: '2026-10-30'
description: OmniaAuto provides Canadian vehicle listings data through a market data platform (MCP) and a RESTful API. It offers real-time inventory, VIN decoding, and market valuation across Canada, accessible via subscription. The service includes CSV snapshots, AI integration, and detailed pricing coverage, targeting developers, analysts, and automotive businesses.
image: https://omniaauto.ca/og-default.png
layout: provider
modified: '2026-10-30'
name: omniaauto-ca
nav: Providers
network: true
overview: 'omniaauto-ca is listed with 1 API on the [APIs.io](https://apis.io/) network: OmniaAuto API. Tagged areas include Company, Automotive, Data, and Markets.


  omniaauto-ca''s developer surface includes pricing, API reference, and 15 more developer resources.'
plans:
- name: omniaauto-ca Plans Pricing
  plan_count: 21
  slug: omniaauto-ca-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/omniaauto-ca/omniaauto-ca-2026-11-03T140534.png
security:
- kind: domain-security
  name: omniaauto-ca Domain Security
  slug: omniaauto-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omniaauto-ca
tags:
- Company
- Automotive
- Data
- Markets
website: https://omniaauto.ca/
---
