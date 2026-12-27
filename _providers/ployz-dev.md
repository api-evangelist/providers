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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Ployz API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Ployz API
  slug: ployz-dev-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/ployz-dev/plans/ployz-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ployz-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ployz-dev/rules/ployz-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ployz-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ployz-dev/vocabulary/ployz-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ployz-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ployz-dev/conformance/ployz-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ployz-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ployz-dev/llms/ployz-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ployz-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/ployz-dev/well-known/ployz-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ployz-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/ployz-dev/hosts/ployz-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ployz-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ployz-dev/vendors/ployz-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ployz-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ployz.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nick-potts
- group: start
  title: ''
  type: GettingStarted
  url: https://ployz.dev/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/ployz-dev/security/ployz-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ployz-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ployz.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://ployz.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ployz.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://ployz.dev/blog
- group: other
  title: ''
  type: RSS
  url: https://ployz.dev/rss.xml
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://ployz.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Ployz provides an agent‑first self‑hosted platform that lets developers deploy applications, preview pull‑request environments, and manage multiple Linux servers without a heavyweight control panel. It offers free tier hosting, paid plans for production workloads, and tools such as Claude code guardrails, database‑URL conversion, domain reporting, and monitoring cost calculators. The service emphasizes security with encrypted secrets, wire‑guard networking, and agent‑driven approvals, targeting developers building SaaS, APIs, and web apps on their own infrastructure.
image: https://ployz.dev/og/index.png?v=2
layout: provider
modified: '2026-11-21'
name: Ployz
nav: Providers
network: true
overview: 'Ployz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Self-Hosted, Deployment, DevOps, and Open Source.


  The Ployz catalog on APIs.io includes 1 Spectral governance ruleset.


  Ployz''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Ployz Plans Pricing
  plan_count: 2
  slug: ployz-dev-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Ployz API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: ployz-dev-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ployz Domain Security
  slug: ployz-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ployz-dev-skill
  slug: ployz-dev-skill
  url: https://artifacts.apis.io/ployz-dev/skills/ployz-dev-skill.md
slug: ployz-dev
tags:
- Platform
- Self-Hosted
- Deployment
- DevOps
- Open Source
website: https://ployz.dev/
---
