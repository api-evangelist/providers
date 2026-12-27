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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 23.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ask your birth chart anything. Vedic and Western astrology computed for your exact birth time and place — every answer names its school and shows the reasoning. No subscription. The service provides t
  name: Kundaly API
  slug: kundaly-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/kundaly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kundaly-com/llms/kundaly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kundaly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kundaly-com/mcp/kundaly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kundaly-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kundaly-com/well-known/kundaly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kundaly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kundaly-com/hosts/kundaly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kundaly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kundaly-com/vendors/kundaly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kundaly-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://kundaly.com/trust/
- group: commercial
  title: ''
  type: Pricing
  url: https://kundaly.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://kundaly.com/app/signin
- group: auth
  href: https://artifacts.apis.io/kundaly-com/security/kundaly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kundaly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kundaly.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kundaly.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kundaly.com/legal/privacy
- group: other
  title: ''
  type: Refunds
  url: https://kundaly.com/legal/refunds
- group: commercial
  href: https://artifacts.apis.io/kundaly-com/terms/kundaly-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kundaly-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kundaly-com/privacy/kundaly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kundaly-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kundaly-com/eligibility/kundaly-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kundaly-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kundaly-com/ai-preferences/kundaly-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kundaly-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kundaly-com/data-license/kundaly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kundaly-com-data-license.yml
created: '2026-10-30'
description: Ask your birth chart anything. Vedic and Western astrology computed for your exact birth time and place — every answer names its school and shows the reasoning. No subscription. The service provides tools to handle unknown birth time, offers rectification, and explains different astrological schools.
image: https://kundaly.com/brand/logo-light.svg
layout: provider
mcp_servers:
- description: Remote MCP server at kundaly.com; 4 tools listed.
  name: kundaly-com MCP Server
  slug: kundaly-com-mcp-yml
modified: '2026-10-30'
name: kundaly-com
nav: Providers
network: true
overview: 'kundaly-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Vedic, Western, and Birth Chart.


  kundaly-com''s developer surface includes pricing and 18 more developer resources.'
plans:
- name: kundaly-com Plans Pricing
  plan_count: 0
  slug: kundaly-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: kundaly-com Rate Limits
  slug: kundaly-com-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/kundaly-com/kundaly-com-2026-11-03T134551.png
security:
- kind: authentication
  name: kundaly-com Authentication
  slug: kundaly-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: kundaly-com Domain Security
  slug: kundaly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kundaly-com
tags:
- Company
- Astrology
- Vedic
- Western
- Birth Chart
website: https://kundaly.com/
---
