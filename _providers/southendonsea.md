---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://southendonsea.city/
  baseurl_source: spec
  conformant_ops: 2
  description: Current and archived source-linked city observations
  name: SouthendOnSea.city Southend Now API
  slug: southendonsea-southend-now-api
artifact_total: 10
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://southendonsea.city/feed.xml
- group: agent
  href: https://artifacts.apis.io/southendonsea/well-known/southendonsea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/southendonsea-well-known.yml
- group: design
  href: https://artifacts.apis.io/southendonsea/conformance/southendonsea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/southendonsea-conformance.yml
- group: design
  href: https://artifacts.apis.io/southendonsea/lifecycle/southendonsea-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/southendonsea-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/southendonsea/authentication/southendonsea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/southendonsea-authentication.yml
- group: design
  href: https://artifacts.apis.io/southendonsea/conventions/southendonsea-conventions.yml
  title: ''
  type: Conventions
  url: conventions/southendonsea-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/southendonsea/plans/southendonsea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/southendonsea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/southendonsea/rate-limits/southendonsea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/southendonsea-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/southendonsea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://southendonsea.city/contact
- group: auth
  href: https://artifacts.apis.io/southendonsea/security/southendonsea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southendonsea-domain-security.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://southendonsea.city/.well-known/apis.json
- group: agent
  href: https://artifacts.apis.io/southendonsea/llms/southendonsea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/southendonsea-llms.txt
- group: company
  title: ''
  type: Website
  url: https://southendonsea.city
- group: docs
  title: ''
  type: Documentation
  url: https://southendonsea.city/data/reuse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://southendonsea.city/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://southendonsea.city/privacy
- group: commercial
  href: https://artifacts.apis.io/southendonsea/terms/southendonsea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/southendonsea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/southendonsea/privacy/southendonsea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/southendonsea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/southendonsea/eligibility/southendonsea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/southendonsea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/southendonsea/ai-preferences/southendonsea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/southendonsea-ai-preferences.yml
created: '2026-08-23'
description: 'SouthendOnSea.city is an independent local information and community-participation platform for Southend-on-Sea, Essex, covering local news, community propositions and public voting, city information and the Southend Science Exhibition. Its public data API — Southend Now — serves unauthenticated, source-linked current and historical observations for the area: weather, designated bathing waters, marine conditions, modelled air quality and flood alerts. Three operations return the current snapshot, a JSON history and a CSV history, refreshed on a 1,800-second interval, with source licensing and attribution preserved in the payload. The platform is independent and unofficial and states plainly that it is not operated by Southend-on-Sea City Council, Essex Police or any election authority.'
examples:
- key_count: 9
  name: SouthendOnSea.city Now Example
  slug: southendonsea-now-example
image: https://southendonsea.city/southend-city-email-brand.png
layout: provider
mcp_servers:
- description: MCP server; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: SouthendOnSea.city MCP Server
  slug: southendonsea-mcp-yml
modified: '2026-10-06'
name: SouthendOnSea.city
nav: Providers
network: true
overview: 'SouthendOnSea.city publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Southend Now API. Tagged areas include Open Data, Southend-on-Sea, Weather, Environment, and local data.


  The SouthendOnSea.city catalog on APIs.io includes 1 Spectral governance ruleset.


  SouthendOnSea.city''s developer surface includes authentication, support, documentation, and 18 more developer resources.'
plans:
- name: SouthendOnSea.city Plans Pricing
  plan_count: 0
  slug: southendonsea-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: SouthendOnSea.city Rate Limits
  slug: southendonsea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SouthendOnSea.city API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: southendonsea-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 27
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 34.3
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/southendonsea/southendonsea-2026-09-02T160255.png
security:
- kind: authentication
  name: SouthendOnSea.city Authentication
  slug: southendonsea-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SouthendOnSea.city Domain Security
  slug: southendonsea-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: southend-current-conditions
  slug: southendonsea-current-conditions
  url: https://artifacts.apis.io/southendonsea/skills/southendonsea-current-conditions.md
- name: southend-history-archive
  slug: southendonsea-history-archive
  url: https://artifacts.apis.io/southendonsea/skills/southendonsea-history-archive.md
slug: southendonsea
tags:
- Open Data
- Southend-on-Sea
- Weather
- Environment
- local data
website: https://southendonsea.city
---
