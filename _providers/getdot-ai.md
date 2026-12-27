---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Dot API
  name: Dot API
  slug: dot-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/getdot-ai/plans/getdot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdot-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getdot-ai/changelog/getdot-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getdot-ai-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getdot.ai/security
- group: design
  href: https://artifacts.apis.io/getdot-ai/conformance/getdot-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getdot-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getdot-ai/llms/getdot-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getdot-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getdot-ai/well-known/getdot-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdot-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdot-ai/hosts/getdot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdot-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getdot.ai/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.getdot.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getdot.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getdot.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getdot.ai/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getdot.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.getdot.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getdot.ai/
- group: auth
  href: https://artifacts.apis.io/getdot-ai/security/getdot-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getdot-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getdot-ai/security/getdot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdot.ai/
created: '2026-11-09'
description: 'getdot-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.getdot.ai/opengraph-image?8131e3bd06dbb154
layout: provider
modified: '2026-11-09'
name: GetDot AI
nav: Providers
network: true
overview: 'GetDot AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Analytics, Data Teams, Slack Integration, and Enterprise Security.


  GetDot AI''s developer surface includes changelog, pricing, getting-started guide, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: GetDot AI Plans Pricing
  plan_count: 1
  slug: getdot-ai-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 24.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getdot-ai/getdot-ai-2026-12-08T212038.png
security:
- kind: domain-security
  name: GetDot AI Domain Security
  slug: getdot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GetDot AI Trust Center
  slug: getdot-ai-trust-center
  summary_line: SOC 2, GDPR
slug: getdot-ai
tags:
- AI Analytics
- Data Teams
- Slack Integration
- Enterprise Security
website: https://getdot.ai/
---
