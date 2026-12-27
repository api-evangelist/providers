---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SPM API as documented publicly: 88 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: SPM API
  slug: getspm-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/getspm-com/plans/getspm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getspm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getspm-com/rules/getspm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getspm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getspm-com/vocabulary/getspm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getspm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getspm-com/conformance/getspm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getspm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getspm-com/well-known/getspm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getspm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getspm-com/hosts/getspm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getspm-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://getspm.com/security
- group: start
  title: ''
  type: Login
  url: https://getspm.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://getspm.com/docs/reference
- group: auth
  href: https://artifacts.apis.io/getspm-com/security/getspm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getspm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getspm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getspm.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getspm.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getspm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getspm.com/privacy
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://getspm.com/docs/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: SPM provides a project memory platform for teams and AI, enabling collaborative decision tracking, work context, and source evidence storage. The service offers integrations with AI models like Codex, Claude, and tools such as Cursor and OpenClaw, and includes features like project creation, documentation, pricing plans, and security controls. It aims to streamline handoffs and maintain continuity across team members and AI agents.
image: https://getspm.com/opengraph-image
layout: provider
modified: '2026-11-10'
name: SPM
nav: Providers
network: true
overview: 'SPM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Memory, Artificial Intelligence, Collaboration, Team Productivity, and Software-as-a-Service.


  The SPM catalog on APIs.io includes 1 Spectral governance ruleset.


  SPM''s developer surface includes API reference, documentation, pricing, and 12 more developer resources.'
plans:
- name: SPM Plans Pricing
  plan_count: 2
  slug: getspm-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: SPM API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: getspm-com-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 25.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 26.2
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getspm-com/getspm-com-2026-12-08T212221.png
security:
- kind: domain-security
  name: SPM Domain Security
  slug: getspm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getspm-com
tags:
- Project Memory
- Artificial Intelligence
- Collaboration
- Team Productivity
- Software-as-a-Service
website: https://getspm.com/
---
