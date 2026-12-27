---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only API exposing guide metadata; documented at https://facilitiesleader.guide/guides
  name: Facilities Leader Guide API
  slug: facilities-leader-guide-api
- description: 'Facilities Leader Guide API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Facilities Leader Guide API
  slug: facilitiesleader-guide-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/facilitiesleader-guide/rules/facilitiesleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/facilitiesleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/facilitiesleader-guide/vocabulary/facilitiesleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facilitiesleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/facilitiesleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/facilitiesleader-guide/conformance/facilitiesleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facilitiesleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facilitiesleader-guide/llms/facilitiesleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facilitiesleader-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/facilitiesleader-guide/mcp/facilitiesleader-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/facilitiesleader-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/facilitiesleader-guide/mcp/facilitiesleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/facilitiesleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/facilitiesleader-guide/hosts/facilitiesleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facilitiesleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/facilitiesleader-guide/vendors/facilitiesleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facilitiesleader-guide-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facilitiesleader.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facilitiesleader.guide/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://facilitiesleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/facilitiesleader-guide/security/facilitiesleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facilitiesleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facilitiesleader.guide/
- group: docs
  title: ''
  type: Documentation
  url: https://facilitiesleader.guide/guides
- group: operate
  title: ''
  type: Support
  url: https://facilitiesleader.guide/help
- group: company
  title: ''
  type: Blog
  url: https://facilitiesleader.guide/magazine
- group: start
  title: ''
  type: SignUp
  url: https://facilitiesleader.guide/account?next=%2F
- group: commercial
  href: https://artifacts.apis.io/facilitiesleader-guide/terms/facilitiesleader-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facilitiesleader-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facilitiesleader-guide/privacy/facilitiesleader-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facilitiesleader-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facilitiesleader-guide/eligibility/facilitiesleader-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facilitiesleader-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/facilitiesleader-guide/data-license/facilitiesleader-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/facilitiesleader-guide-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is public but no machine‑readable contract belonging to this provider was found.
  evidence:
  - status: 200
    url: https://facilitiesleader.guide/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Facilities Leader Guide is a resource offering comprehensive guides, articles, and tools for facilities management professionals. It provides a searchable library of guides on facilities and grounds leadership, practical advice, and community support to help run buildings and grounds efficiently. Part of the Bicycle Guide network, the site aims to empower facility leaders with actionable insights and best practices.
image: https://facilitiesleader.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: Remote MCP server at facilitiesleader.guide.
  name: Facilities Leader Guide MCP Server
  slug: facilitiesleader-guide-mcp-yml
modified: '2026-11-07'
name: Facilities Leader Guide
nav: Providers
network: true
overview: 'Facilities Leader Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Facilities, Management, Guides, Leadership, and Bicycle Guide.


  The Facilities Leader Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Facilities Leader Guide''s developer surface includes API reference, documentation, support, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Facilities Leader Guide Plans Pricing
  plan_count: 0
  slug: facilitiesleader-guide-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Facilities Leader Guide API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: facilitiesleader-guide-rules
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.21
  coverage:
    artifact_dirs: 32
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 21.4
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Facilities Leader Guide Authentication
  slug: facilitiesleader-guide-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Facilities Leader Guide Domain Security
  slug: facilitiesleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: facilitiesleader-guide
tags:
- Facilities
- Management
- Guides
- Leadership
- Bicycle Guide
website: https://facilitiesleader.guide/
---
