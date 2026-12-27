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
- description: API for Convosight platform (no public documentation found)
  name: Convosight API
  slug: convosight-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/convosight/llms/convosight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convosight-llms.txt
- group: other
  href: https://artifacts.apis.io/convosight/hosts/convosight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convosight-hosts.yml
- group: other
  href: https://artifacts.apis.io/convosight/vendors/convosight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convosight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convosight.com/policies/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convosight.com/policies/privacy
- group: auth
  href: https://artifacts.apis.io/convosight/security/convosight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convosight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.convosight.com
- group: commercial
  href: https://artifacts.apis.io/convosight/terms/convosight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convosight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convosight/privacy/convosight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convosight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convosight/eligibility/convosight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convosight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convosight/ai-preferences/convosight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convosight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convosight/data-license/convosight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convosight-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at the API host.
  evidence:
  - status: 404
    url: https://api.convosight.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Convosight provides an enterprise video social intelligence platform that analyzes social video and comments across channels to deliver consumer insights for brand, marketing, research, and product development teams. It serves large brands that need multilingual, multi‑channel video analysis to inform decisions.
image: https://www.convosight.com/og-image.png
layout: provider
modified: '2026-10-10'
name: Convosight
nav: Providers
network: true
overview: Convosight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Intelligence, Video Analytics, Consumer Insights, Market Research, and Brand Analytics.
random_paper: 12
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/convosight/convosight-2026-11-03T125252.png
security:
- kind: domain-security
  name: Convosight Domain Security
  slug: convosight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: convosight
tags:
- Social Intelligence
- Video Analytics
- Consumer Insights
- Market Research
- Brand Analytics
- Multilingual Intelligence
website: https://www.convosight.com
---
