---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fiuto provides a user research platform; API details are described in the documentation but no machine‑readable contract is publicly available.
  name: Fiuto API
  slug: fiuto-api
- baseURL: https://••••••.fiuto.ai
  baseurl_source: declared
  description: 'Fiuto API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fiuto API
  slug: fiuto-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fiuto-ai/plans/fiuto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiuto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fiuto-ai/rules/fiuto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fiuto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fiuto-ai/vocabulary/fiuto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiuto-ai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/fiuto-ai/changelog/fiuto-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fiuto-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/fiuto-ai/conformance/fiuto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiuto-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fiuto-ai/llms/fiuto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiuto-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fiuto-ai/hosts/fiuto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiuto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiuto-ai/vendors/fiuto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiuto-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiuto.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://fiuto.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiuto.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.fiuto.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://fiuto.ai/changelog/
- group: company
  title: ''
  type: Blog
  url: https://fiuto.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.fiuto.ai/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://help.fiuto.ai/
- group: auth
  href: https://artifacts.apis.io/fiuto-ai/security/fiuto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiuto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiuto.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://fiuto.ai/pricing/
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://fiuto.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fiuto provides a full‑cycle user research platform for builders and small teams. It writes study designs, runs them with AI respondents and real participants, then synthesises findings into a shareable deck. The service aims to make user research accessible without prior experience, offering free and paid plans.
image: https://fiuto.ai/og-default.png
layout: provider
modified: '2026-11-08'
name: Fiuto
nav: Providers
network: true
overview: 'Fiuto is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include User Research, Software-as-a-Service, Artificial Intelligence, No-Code, and Startups.


  The Fiuto catalog on APIs.io includes 1 Spectral governance ruleset.


  Fiuto''s developer surface includes changelog, engineering blog, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: Fiuto Plans Pricing
  plan_count: 3
  slug: fiuto-ai-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Fiuto API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: fiuto-ai-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fiuto Domain Security
  slug: fiuto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiuto-ai
tags:
- User Research
- Software-as-a-Service
- Artificial Intelligence
- No-Code
- Startups
website: https://fiuto.ai/
---
