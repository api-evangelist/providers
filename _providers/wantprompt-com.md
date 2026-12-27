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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WantPrompt Agent API Agentic Access
  operation_count: 2
  slug: wantprompt-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://relay.wantprompt.com
  baseurl_source: declared
  description: The Functions API from WantPrompt Agent API, for functions.
  name: WantPrompt Agent API Functions API
  slug: wantprompt-com-functions-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/wantprompt-com/agentic-access/wantprompt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wantprompt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wantprompt-com/rules/wantprompt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wantprompt-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/wantprompt-com/changelog/wantprompt-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wantprompt-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/wantprompt-com/conformance/wantprompt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wantprompt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wantprompt-com/llms/wantprompt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wantprompt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wantprompt-com/a2a/wantprompt-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wantprompt-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wantprompt-com/well-known/wantprompt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wantprompt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wantprompt-com/hosts/wantprompt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wantprompt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wantprompt-com/vendors/wantprompt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wantprompt-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wantprompt.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://wantprompt.com/blog/free-ai-image-prompts.html
- group: docs
  title: ''
  type: APIReference
  url: https://wantprompt.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/wantprompt-com/security/wantprompt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wantprompt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wantprompt.com
- group: docs
  title: ''
  type: Documentation
  url: https://wantprompt.com/openapi.json
created: '2026-12-13'
description: WantPrompt provides a free, searchable library of high‑quality AI prompts covering writing, marketing, business, coding, image generation and more. Users can copy, customize, and run prompts with built‑in AI or a three‑step polish that drafts, checks and improves output, all without signup.
layout: provider
modified: '2026-12-13'
name: WantPrompt Agent API
nav: Providers
network: true
overview: 'WantPrompt Agent API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Functions API. Tagged areas include Company, Artificial Intelligence, Prompts, Library, and Free.


  The WantPrompt Agent API catalog on APIs.io includes 1 Spectral governance ruleset.


  WantPrompt Agent API''s developer surface includes changelog, engineering blog, API reference, documentation, and 11 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: WantPrompt Agent API API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: wantprompt-com-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 18.6
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: WantPrompt Agent API Domain Security
  slug: wantprompt-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: wantprompt-com
tags:
- Company
- Artificial Intelligence
- Prompts
- Library
- Free
website: https://wantprompt.com
---
