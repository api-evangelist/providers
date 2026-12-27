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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/syncsmart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/syncsmart/llms/syncsmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncsmart-llms.txt
- group: other
  href: https://artifacts.apis.io/syncsmart/hosts/syncsmart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syncsmart-hosts.yml
- group: other
  href: https://artifacts.apis.io/syncsmart/vendors/syncsmart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syncsmart-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syncsmart.io/terms-of-use-syncsmart
- group: operate
  title: ''
  type: Support
  url: https://support.syncsmart.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syncsmart.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.syncsmart.io/wix/getting-started
- group: auth
  href: https://artifacts.apis.io/syncsmart/security/syncsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncsmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syncsmart.io/
- group: commercial
  href: https://artifacts.apis.io/syncsmart/terms/syncsmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syncsmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syncsmart/privacy/syncsmart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syncsmart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syncsmart/eligibility/syncsmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syncsmart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/syncsmart/ai-preferences/syncsmart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/syncsmart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/syncsmart/data-license/syncsmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syncsmart-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The MCP endpoint https://support.syncsmart.io/mcp returns HTTP 403, indicating the API is behind an authentication wall.
  evidence:
  - status: 403
    url: https://support.syncsmart.io/mcp
  reason: sales-gate
  state: gated
created: '2026-10-28'
description: SyncSmart, a Lynton subsidiary based in Katy, Texas, offers self‑service and custom HubSpot integration solutions, including packaged apps and extensions, to help organizations align sales and marketing data and workflows. The platform provides usage‑based pricing and supports both SaaS and on‑premise deployments, enabling businesses to scale their HubSpot ecosystem efficiently.
image: https://www.syncsmart.io/assets/74005.fs1.hubspotusercontent-na1.net/hubfs/74005/2022/SyncSmart%20Logo/syncsmart-logo-header.svg
layout: provider
modified: '2026-10-28'
name: SyncSmart
nav: Providers
network: true
overview: 'SyncSmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, HubSpot, Marketing, Sales, and Automation.


  SyncSmart''s developer surface includes support, getting-started guide, and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syncsmart/syncsmart-2026-11-03T144232.png
security:
- kind: domain-security
  name: SyncSmart Domain Security
  slug: syncsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syncsmart
tags:
- Integration
- HubSpot
- Marketing
- Sales
- Automation
website: https://syncsmart.io/
---
