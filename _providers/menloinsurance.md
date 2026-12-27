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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/menloinsurance/mcp/menloinsurance-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/menloinsurance-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/menloinsurance/llms/menloinsurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menloinsurance-llms.txt
- group: agent
  href: https://artifacts.apis.io/menloinsurance/well-known/menloinsurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/menloinsurance-well-known.yml
- group: other
  href: https://artifacts.apis.io/menloinsurance/hosts/menloinsurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menloinsurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/menloinsurance/vendors/menloinsurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/menloinsurance-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.menloinsurance.com/support
- group: auth
  href: https://artifacts.apis.io/menloinsurance/security/menloinsurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menloinsurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.menloinsurance.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.menloinsurance.com/ai-assistants
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.menloinsurance.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.menloinsurance.com/privacy
- group: commercial
  href: https://artifacts.apis.io/menloinsurance/terms/menloinsurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/menloinsurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/menloinsurance/privacy/menloinsurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/menloinsurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/menloinsurance/eligibility/menloinsurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/menloinsurance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/menloinsurance/ai-preferences/menloinsurance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/menloinsurance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/menloinsurance/data-license/menloinsurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/menloinsurance-data-license.yml
coverage:
  checked: '2026-10-05'
  detail: MCP endpoint returns 405 indicating JSON-RPC requires POST, no public API.
  evidence:
  - status: 405
    url: https://www.menloinsurance.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-05'
description: Menlo Insurance Services is an independent insurance brokerage offering a range of commercial and personal insurance products. They provide quote services for various coverages such as property, flood, workers' compensation, liability, and specialty lines, acting as a broker to compare carriers and find suitable policies for businesses and individuals.
layout: provider
modified: '2026-10-05'
name: Menlo Insurance Services
nav: Providers
network: true
overview: 'Menlo Insurance Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Brokerage, Commercial, Personal, and Quotes.


  Menlo Insurance Services'' developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/menloinsurance/menloinsurance-2026-11-03T135455.png
security:
- kind: domain-security
  name: Menlo Insurance Services Domain Security
  slug: menloinsurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: menloinsurance
tags:
- Insurance
- Brokerage
- Commercial
- Personal
- Quotes
website: https://www.menloinsurance.com
---
