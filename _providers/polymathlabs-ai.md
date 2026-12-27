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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/polymathlabs-ai/hosts/polymathlabs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polymathlabs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/polymathlabs-ai/vendors/polymathlabs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polymathlabs-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polymathlabs-ai/security/polymathlabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polymathlabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polymathlabs.ai/
- group: company
  title: ''
  type: Blog
  url: https://polymathlabs.ai/blog
- group: company
  title: ''
  type: Careers
  url: https://polymathlabs.ai/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polymathlabs.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polymathlabs.ai/terms
- group: auth
  title: ''
  type: Trust
  url: https://trust.polymathlabs.ai
- group: commercial
  href: https://artifacts.apis.io/polymathlabs-ai/terms/polymathlabs-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polymathlabs-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polymathlabs-ai/privacy/polymathlabs-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polymathlabs-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polymathlabs-ai/eligibility/polymathlabs-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polymathlabs-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polymathlabs-ai/ai-preferences/polymathlabs-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polymathlabs-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polymathlabs-ai/data-license/polymathlabs-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polymathlabs-ai-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.polymathlabs.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Polymath AI Labs builds simulation environments for training and evaluating autonomous AI agents. Their platform provides data, tasks, and verifiers enabling agents to learn through realistic experiences. Backed by Base10, Cervin Ventures, Y Combinator, and others, Polymath aims to advance safe, highly capable AI systems for autonomous work over long horizons.
image: https://polymathlabs.ai/og-image.png
layout: provider
modified: '2026-10-29'
name: Polymath
nav: Providers
network: true
overview: 'Polymath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Simulation, and Autonomous Agents.


  Polymath''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polymathlabs-ai/polymathlabs-ai-2026-11-03T141357.png
security:
- kind: domain-security
  name: Polymath Domain Security
  slug: polymathlabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polymathlabs-ai
tags:
- Company
- Artificial Intelligence
- Simulation
- Autonomous Agents
website: https://polymathlabs.ai/
---
