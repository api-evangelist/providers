---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/clearyst/rate-limits/clearyst-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearyst-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearyst/plans/clearyst-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearyst-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearyst/conformance/clearyst-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearyst-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearyst/llms/clearyst-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearyst-llms.txt
- group: auth
  href: https://artifacts.apis.io/clearyst/well-known/clearyst-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearyst-help-security.txt
- group: agent
  href: https://artifacts.apis.io/clearyst/well-known/clearyst-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearyst-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearyst/hosts/clearyst-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearyst-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearyst/vendors/clearyst-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearyst-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearyst.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.clearyst.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearyst.com/legal/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.clearyst.com/en/articles/15889727-getting-started-with-clearyst-benchmark
- group: docs
  title: ''
  type: Documentation
  url: https://help.clearyst.com/
- group: auth
  href: https://artifacts.apis.io/clearyst/security/clearyst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearyst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearyst.com/
- group: commercial
  href: https://artifacts.apis.io/clearyst/terms/clearyst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearyst-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearyst/privacy/clearyst-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearyst-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearyst/eligibility/clearyst-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearyst-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clearyst/ai-preferences/clearyst-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clearyst-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clearyst/data-license/clearyst-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearyst-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.clearyst.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Clearyst provides a sustainability operating system for mid‑market and enterprise organizations, offering tools for EPR compliance, GHG reporting, supply‑chain sustainability, workforce engagement, and other ESG initiatives. Their platform integrates data‑driven solutions to help companies meet regulatory requirements and sustainability goals across multiple jurisdictions.
image: https://www.clearyst.com/images/og-default.jpg
layout: provider
modified: '2026-10-08'
name: Clearyst
nav: Providers
network: true
overview: 'Clearyst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, ESG, Platform, Software, and Enterprise.


  Clearyst''s developer surface includes support, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Clearyst Plans Pricing
  plan_count: 2
  slug: clearyst-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Clearyst Rate Limits
  slug: clearyst-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 28.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearyst/clearyst-2026-11-03T124354.png
security:
- kind: domain-security
  name: Clearyst Domain Security
  slug: clearyst-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clearyst
tags:
- Sustainability
- ESG
- Platform
- Software
- Enterprise
website: https://www.clearyst.com/
---
