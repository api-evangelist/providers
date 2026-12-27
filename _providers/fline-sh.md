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
- description: API documentation is provided at the developer docs site, but no machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: fline API
  slug: fline-api
- description: 'fline API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: fline API
  slug: fline-sh-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/fline-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fline-sh/vendors/fline-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fline-sh-vendors.yml
- group: design
  href: https://artifacts.apis.io/fline-sh/rules/fline-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/fline-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/fline-sh/vocabulary/fline-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fline-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fline-sh/conformance/fline-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fline-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fline-sh/llms/fline-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fline-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/fline-sh/hosts/fline-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fline-sh-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fline.sh/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fline.sh
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fline.sh/privacy
- group: auth
  href: https://artifacts.apis.io/fline-sh/security/fline-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fline-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fline.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://fline.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fline.sh/docs/connect-claude-code
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://fline.sh/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: fline is a platform that lets developers deploy apps built with Claude Code directly to the web. It provides a private beta service where users can get a shareable link, a personal database, and secure hosting with automatic SSL. The service includes a dashboard for managing deployments, viewing logs, and monitoring resource usage. It aims to simplify the deployment workflow for AI‑generated applications, offering a seamless experience from code to live URL.
image: https://fline.sh/og.png
layout: provider
modified: '2026-11-08'
name: fline
nav: Providers
network: true
overview: 'fline is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Deployment, Artificial Intelligence, Cloud, and Private Beta.


  The fline catalog on APIs.io includes 1 Spectral governance ruleset.


  fline''s developer surface includes documentation, getting-started guide, and 12 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: fline API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: fline-sh-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 22.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fline-sh/fline-sh-2026-12-08T205923.png
security:
- kind: domain-security
  name: fline Domain Security
  slug: fline-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fline-sh
tags:
- Platform
- Deployment
- Artificial Intelligence
- Cloud
- Private Beta
website: https://fline.sh/
---
