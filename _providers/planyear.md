---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
api_count: 1
apis:
- description: PlanYear developer portal providing API information, but the API reference is gated.
  name: PlanYear API
  slug: planyear-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/planyear/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/planyear/components/planyear-components.yml
  title: ''
  type: Components
  url: components/planyear-components.yml
- group: design
  href: https://artifacts.apis.io/planyear/conformance/planyear-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planyear-conformance.yml
- group: other
  href: https://artifacts.apis.io/planyear/hosts/planyear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planyear-hosts.yml
- group: other
  href: https://artifacts.apis.io/planyear/vendors/planyear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planyear-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planyear.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://planyear.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planyear.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/planyear/security/planyear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planyear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planyear.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.planyear.com
- group: operate
  title: ''
  type: Support
  url: https://planyear.com/contact
- group: commercial
  href: https://artifacts.apis.io/planyear/terms/planyear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planyear-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planyear/privacy/planyear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planyear-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planyear/eligibility/planyear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planyear-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/planyear/ai-preferences/planyear-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/planyear-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/planyear/data-license/planyear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planyear-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Access to the API reference is blocked by a 403 partner portal login at https://portal.planyear.com/mcp.
  evidence:
  - status: 403
    url: https://portal.planyear.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-29'
description: PlanYear provides an AI‑native platform for the benefits industry, offering the BEACON platform for benefits consultants and the RAPID solution for insurance carriers. Built by benefits professionals, the platform reads, cleans, and formats census files, plan documents, RFPs, and renewals, enabling consultants to focus on strategic guidance and carriers to quote efficiently. The service combines deep industry knowledge with modern AI to return time to relationships and growth.
image: https://cdn.prod.website-files.com/68889aefbde1e55ca71a9944/6adb5ea932e169e23330c029_home-og-image.jpg
layout: provider
modified: '2026-10-29'
name: PlanYear
nav: Providers
network: true
overview: 'PlanYear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Benefits, Insurance, Platform, and Consulting.


  PlanYear''s developer surface includes support and 16 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 0
  name: PlanYear Rate Limits
  slug: planyear-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 16.6
      score: 15.8
      weight: 0.15
    base: 17.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planyear/planyear-2026-11-03T141303.png
security:
- kind: authentication
  name: PlanYear Authentication
  slug: planyear-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: PlanYear Domain Security
  slug: planyear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planyear
tags:
- Artificial Intelligence
- Benefits
- Insurance
- Platform
- Consulting
website: https://planyear.com
---
