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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides calculators for California court deadlines via a web interface; no public machine-readable API contract is available.
  name: CalCourtDeadlines API
  slug: calcourtdeadlines-api
- description: 'CalCourtDeadlines.com API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: CalCourtDeadlines.com API
  slug: calcourtdeadlines-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/calcourtdeadlines-com/rules/calcourtdeadlines-com-rules.yml
  title: ''
  type: Spectral
  url: rules/calcourtdeadlines-com-rules.yml
- group: design
  href: https://artifacts.apis.io/calcourtdeadlines-com/vocabulary/calcourtdeadlines-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/calcourtdeadlines-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/calcourtdeadlines-com/changelog/calcourtdeadlines-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/calcourtdeadlines-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/calcourtdeadlines-com/conformance/calcourtdeadlines-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calcourtdeadlines-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calcourtdeadlines-com/llms/calcourtdeadlines-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calcourtdeadlines-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/calcourtdeadlines-com/mcp/calcourtdeadlines-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calcourtdeadlines-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/calcourtdeadlines-com/hosts/calcourtdeadlines-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calcourtdeadlines-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/calcourtdeadlines-com/vendors/calcourtdeadlines-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calcourtdeadlines-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://calcourtdeadlines.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://calcourtdeadlines.com/changelog
- group: auth
  href: https://artifacts.apis.io/calcourtdeadlines-com/security/calcourtdeadlines-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calcourtdeadlines-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calcourtdeadlines.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calcourtdeadlines.com/privacy
- group: company
  title: ''
  type: About
  url: https://calcourtdeadlines.com/about
- group: other
  href: https://artifacts.apis.io/calcourtdeadlines-com/privacy/calcourtdeadlines-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calcourtdeadlines-com-privacy-policy.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite public documentation pages.
  evidence:
  - status: 405
    url: https://calcourtdeadlines.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: CalCourtDeadlines.com provides free California court deadline calculators for discovery responses, trial chain, motions, and other procedural dates. The site offers over 70 verified rules, CCP citations, and applies court holidays automatically, requiring no login.
image: https://calcourtdeadlines.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at calcourtdeadlines.com.
  name: CalCourtDeadlines.com MCP Server
  slug: calcourtdeadlines-com-mcp-yml
modified: '2026-11-03'
name: CalCourtDeadlines.com
nav: Providers
network: true
overview: 'CalCourtDeadlines.com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, California, Court, and Deadlines.


  The CalCourtDeadlines.com catalog on APIs.io includes 1 Spectral governance ruleset.


  CalCourtDeadlines.com''s developer surface includes changelog and 14 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: CalCourtDeadlines.com API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: calcourtdeadlines-com-rules
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 17.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.01
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/calcourtdeadlines-com/calcourtdeadlines-com-2026-12-08T195158.png
security:
- kind: domain-security
  name: CalCourtDeadlines.com Domain Security
  slug: calcourtdeadlines-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calcourtdeadlines-com
tags:
- Legal Tech
- California
- Court
- Deadlines
website: https://calcourtdeadlines.com/
---
