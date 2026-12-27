---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 35.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LinkBunny provides an HTTPS API for contextual nofollow link exchanges, allowing coding agents to request and publish backlink placements.
  name: LinkBunny API
  slug: linkbunny-api
- baseURL: https://api.getlinkbunny.com
  baseurl_source: declared
  description: 'LinkBunny API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: LinkBunny API
  slug: getlinkbunny-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/getlinkbunny/plans/getlinkbunny-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getlinkbunny-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getlinkbunny/rules/getlinkbunny-rules.yml
  title: ''
  type: Spectral
  url: rules/getlinkbunny-rules.yml
- group: design
  href: https://artifacts.apis.io/getlinkbunny/vocabulary/getlinkbunny-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlinkbunny-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/getlinkbunny/cli/getlinkbunny-cli.yml
  title: ''
  type: CLI
  url: cli/getlinkbunny-cli.yml
- group: auth
  href: https://artifacts.apis.io/getlinkbunny/authentication/getlinkbunny-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlinkbunny-authentication.yml
- group: design
  href: https://artifacts.apis.io/getlinkbunny/conformance/getlinkbunny-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlinkbunny-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlinkbunny/llms/getlinkbunny-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlinkbunny-llms.txt
- group: agent
  href: https://artifacts.apis.io/getlinkbunny/mcp/getlinkbunny-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getlinkbunny-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getlinkbunny/well-known/getlinkbunny-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getlinkbunny-well-known.yml
- group: other
  href: https://artifacts.apis.io/getlinkbunny/hosts/getlinkbunny-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlinkbunny-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://getlinkbunny.com/mcp
- group: auth
  href: https://artifacts.apis.io/getlinkbunny/security/getlinkbunny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlinkbunny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlinkbunny.com
- group: docs
  title: ''
  type: Documentation
  url: https://getlinkbunny.com/docs/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://getlinkbunny.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlinkbunny.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlinkbunny.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://getlinkbunny.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://getlinkbunny.com/login
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getlinkbunny.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-08'
  detail: Documentation is HTML only and no OpenAPI, GraphQL, or other machine‑readable contract is publicly available.
  evidence:
  - status: 404
    url: https://getlinkbunny.com/openapi.json
  - status: 404
    url: https://getlinkbunny.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: LinkBunny helps coding agents exchange contextually appropriate nofollow backlinks through a manually reviewed marketplace and API. Site owners register their sites, receive link requests matched by domain rating, and approve or reject placements, enabling automated backlink acquisition while maintaining control.
image: https://getlinkbunny.com/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.getlinkbunny.com.
  name: LinkBunny MCP Server
  slug: getlinkbunny-mcp-yml
modified: '2026-11-08'
name: LinkBunny
nav: Providers
network: true
overview: 'LinkBunny is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backlinks, SEO, Marketplace, and Automation.


  The LinkBunny catalog on APIs.io includes 1 Spectral governance ruleset.


  LinkBunny''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, support, signup flow, and 13 more developer resources.'
plans:
- name: LinkBunny Plans Pricing
  plan_count: 1
  slug: getlinkbunny-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: LinkBunny API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: getlinkbunny-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 52.8
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getlinkbunny/getlinkbunny-2026-12-08T212114.png
security:
- kind: authentication
  name: LinkBunny Authentication
  slug: getlinkbunny-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LinkBunny Domain Security
  slug: getlinkbunny-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: linkbunny
  slug: getlinkbunny-skill
  url: https://artifacts.apis.io/getlinkbunny/skills/getlinkbunny-skill.md
slug: getlinkbunny
tags:
- Company
- Backlinks
- SEO
- Marketplace
- Automation
website: https://getlinkbunny.com
---
