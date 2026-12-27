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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for ServerAdmin.ai platform, providing endpoints for server management, monitoring and alerts.
  name: ServerAdmin.ai API
  slug: serveradmin-ai-api-2
- baseURL: https://api.serveradmin.ai
  baseurl_source: declared
  description: 'ServerAdmin.ai API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: ServerAdmin.ai API
  slug: serveradmin-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/serveradmin-ai/plans/serveradmin-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serveradmin-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serveradmin-ai/rules/serveradmin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/serveradmin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/serveradmin-ai/vocabulary/serveradmin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serveradmin-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/serveradmin-ai/conformance/serveradmin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serveradmin-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/serveradmin-ai/hosts/serveradmin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serveradmin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/serveradmin-ai/vendors/serveradmin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serveradmin-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://serveradmin.ai/changelog
- group: auth
  href: https://artifacts.apis.io/serveradmin-ai/security/serveradmin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serveradmin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serveradmin.ai
- group: docs
  title: ''
  type: Documentation
  url: https://serveradmin.ai/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://serveradmin.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://serveradmin.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://serveradmin.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://serveradmin.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://serveradmin.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serveradmin.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serveradmin.ai/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.serveradmin.ai
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://serveradmin.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: ServerAdmin.ai provides an AI‑driven server administration platform for Linux web‑hosting environments. It automatically detects issues, proposes exact fixes, and executes them with operator approval, delivering rapid resolution and continuous monitoring. The service includes health audits, real‑time alerts, and a command‑line agent that works behind firewalls, aiming to reduce mean‑time‑to‑repair from minutes to seconds across thousands of servers.
layout: provider
modified: '2026-11-12'
name: ServerAdmin.ai
nav: Providers
network: true
overview: 'ServerAdmin.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Server Administration, Linux, DevOps, and Automation.


  The ServerAdmin.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  ServerAdmin.ai''s developer surface includes changelog, documentation, getting-started guide, support, pricing, signup flow, and 12 more developer resources.'
plans:
- name: ServerAdmin.ai Plans Pricing
  plan_count: 4
  slug: serveradmin-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: ServerAdmin.ai API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: serveradmin-ai-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ServerAdmin.ai Domain Security
  slug: serveradmin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serveradmin-ai
tags:
- Artificial Intelligence
- Server Administration
- Linux
- DevOps
- Automation
- Monitoring
website: https://serveradmin.ai
---
