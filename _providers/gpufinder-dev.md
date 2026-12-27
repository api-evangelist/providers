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
    agent_skills: documented
    agentic_access: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: gpufinder-dev Agentic Access
  operation_count: 1
  slug: gpufinder-dev-agentic-access
  summary_line: 1 operation
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/gpufinder-dev/agentic-access/gpufinder-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gpufinder-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gpufinder-dev/rules/gpufinder-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/gpufinder-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/gpufinder-dev/vocabulary/gpufinder-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpufinder-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gpufinder-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gpufinder-dev/conformance/gpufinder-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpufinder-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpufinder-dev/llms/gpufinder-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpufinder-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/gpufinder-dev/well-known/gpufinder-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpufinder-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpufinder-dev/hosts/gpufinder-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpufinder-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpufinder-dev/vendors/gpufinder-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpufinder-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/gpufinder-dev/packages/gpufinder-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/gpufinder-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/gpufinder-dev/packages/gpufinder-dev-packages.yml
  title: ''
  type: Packages
  url: packages/gpufinder-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpufinder.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpufinder.dev/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gpufinder.dev/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://gpufinder.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://gpufinder.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gpufinder.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/gpufinder-dev/security/gpufinder-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpufinder-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpufinder.dev/
created: '2026-11-10'
description: GPU Finder provides a comparison of cloud GPU pricing, stock and history across 36 providers, allowing developers and operators to search and filter GPU models, regions and server configurations based on hourly refreshed price and availability data.
image: https://gpufinder.dev/api/og/site
layout: provider
modified: '2026-11-10'
name: gpufinder-dev
nav: Providers
network: true
overview: 'gpufinder-dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud GPU, Pricing Comparison, and GPU Marketplace.


  The gpufinder-dev catalog on APIs.io includes 1 Spectral governance ruleset.


  gpufinder-dev''s developer surface includes changelog, engineering blog, API reference, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: gpufinder-dev API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: gpufinder-dev-rules
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.8
    catalog_earned_first_party: 0.0
    catalog_gap: 87.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 17.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gpufinder-dev/gpufinder-dev-2026-12-08T213033.png
security:
- kind: domain-security
  name: gpufinder-dev Domain Security
  slug: gpufinder-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gpufinder-dev
tags:
- Cloud GPU
- Pricing Comparison
- GPU Marketplace
website: https://gpufinder.dev/
---
