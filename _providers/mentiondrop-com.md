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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MentionDrop API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MentionDrop API
  slug: mentiondrop-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/mentiondrop-com/capabilities/mentiondrop-com-capability-edges.yml
  title: MentionDrop Business Capability Map
  type: CapabilityMap
  url: capabilities/mentiondrop-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mentiondrop-com/plans/mentiondrop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentiondrop-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentiondrop-com/rules/mentiondrop-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mentiondrop-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mentiondrop-com/vocabulary/mentiondrop-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentiondrop-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/mentiondrop-com/changelog/mentiondrop-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mentiondrop-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mentiondrop-com/authentication/mentiondrop-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentiondrop-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mentiondrop-com/conformance/mentiondrop-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentiondrop-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mentiondrop-com/llms/mentiondrop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentiondrop-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mentiondrop-com/mcp/mentiondrop-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mentiondrop-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mentiondrop-com/well-known/mentiondrop-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentiondrop-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentiondrop-com/hosts/mentiondrop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentiondrop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentiondrop-com/vendors/mentiondrop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentiondrop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mentiondrop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mentiondrop.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mentiondrop.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mentiondrop.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.mentiondrop.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.mentiondrop.com/sign-up?source=agent_setup_prompt
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mentiondrop.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.mentiondrop.com/docs/api
- group: auth
  href: https://artifacts.apis.io/mentiondrop-com/security/mentiondrop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentiondrop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentiondrop.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mentiondrop.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.mentiondrop.com/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MentionDrop provides bounded-source brand mention monitoring for founders, marketers, brand managers, PR teams, and indie hackers. It watches Reddit, Google News, search results and other web sources, delivering AI‑generated summaries, sentiment analysis and actionable alerts via email, Slack or webhook. Plans start at $29/month for starter features, with a Pro tier offering more keywords and longer history.
image: https://www.mentiondrop.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.mentiondrop.com requiring an API key.
  name: MentionDrop MCP Server
  slug: mentiondrop-com-mcp-yml
modified: '2026-11-18'
name: MentionDrop
nav: Providers
network: true
overview: 'MentionDrop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Monitoring, Artificial Intelligence, Software-as-a-Service, and Marketing.


  The MentionDrop catalog on APIs.io includes 1 Spectral governance ruleset.


  MentionDrop''s developer surface includes changelog, authentication, pricing, engineering blog, signup flow, getting-started guide, API reference, and 17 more developer resources.'
plans:
- name: MentionDrop Plans Pricing
  plan_count: 2
  slug: mentiondrop-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: MentionDrop API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: mentiondrop-com-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 38.8
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mentiondrop-com/mentiondrop-com-2026-12-08T230742.png
security:
- kind: authentication
  name: MentionDrop Authentication
  slug: mentiondrop-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MentionDrop Domain Security
  slug: mentiondrop-com-domain-security
  summary_line: TLSv1.3
slug: mentiondrop-com
tags:
- Company
- Brand Monitoring
- Artificial Intelligence
- Software-as-a-Service
- Marketing
website: https://mentiondrop.com/
---
