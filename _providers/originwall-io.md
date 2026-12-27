---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Origin Wall Agentic Access
  operation_count: 6
  slug: originwall-io-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 2
apis:
- description: Remote, read-only, no-auth MCP server (Streamable HTTP) exposing search, lookup, latest-entries and category tools over the Origin Wall launch-case corpus.
  name: Origin Wall MCP Server
  slug: origin-wall-mcp
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Ask API from Origin Wall, for ask.
  name: Origin Wall Ask API
  slug: originwall-io-ask-api
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Card API from Origin Wall, for card.
  name: Origin Wall Card API
  slug: originwall-io-card-api
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Cards API from Origin Wall, for cards.
  name: Origin Wall Cards API
  slug: originwall-io-cards-api
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Events API from Origin Wall, for events.
  name: Origin Wall Events API
  slug: originwall-io-events-api
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Feed API from Origin Wall, for feed.
  name: Origin Wall Feed API
  slug: originwall-io-feed-api
- baseURL: https://originwall.io
  baseurl_source: declared
  description: The Mcp API from Origin Wall, for mcp.
  name: Origin Wall MCP API
  slug: originwall-io-mcp-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/originwall-io/agentic-access/originwall-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/originwall-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/originwall-io/rate-limits/originwall-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/originwall-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/originwall-io/plans/originwall-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/originwall-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/originwall-io/rules/originwall-io-rules.yml
  title: ''
  type: Spectral
  url: rules/originwall-io-rules.yml
- group: design
  href: https://artifacts.apis.io/originwall-io/vocabulary/originwall-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/originwall-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/originwall-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/originwall-io/conventions/originwall-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/originwall-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/originwall-io/authentication/originwall-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/originwall-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/originwall-io/errors/originwall-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/originwall-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/originwall-io/conformance/originwall-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/originwall-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/originwall-io/overlays/originwall-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/originwall-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/originwall-io/llms/originwall-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/originwall-io-llms.txt
- group: build
  href: https://artifacts.apis.io/originwall-io/mcp/originwall-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/originwall-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/originwall-io/well-known/originwall-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/originwall-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/originwall-io/hosts/originwall-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/originwall-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/originwall-io/vendors/originwall-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/originwall-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/originwall-io/security/originwall-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/originwall-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://originwall.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://originwall.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://originwall.io/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://originwall.io/llms.txt
- group: commercial
  title: ''
  type: License
  url: https://originwall.io/license.xml
- group: company
  title: ''
  type: About
  url: https://originwall.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://originwall.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://originwall.io/takedown
created: '2026-12-25'
description: Origin Wall is a curated public wall of AI-built products and agent use cases, where each card records the product's origin, an evidence link and a revenue disclosure with a stated verification level. It publishes a read-only, no-auth JSON API (feed, cited Q&A, single card), a remote read-only MCP server, llms.txt, and JSON/CSV data exports under the RSL 1.0 license with attribution.
image: https://originwall.io/img/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at originwall.io over streamable HTTP; 4 tools listed.
  name: Origin Wall MCP Server
  slug: origin-wall-cases
modified: '2026-12-25'
name: Origin Wall
nav: Providers
network: true
overview: 'Origin Wall publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ask API, Card API, Cards API, and 4 more. Tagged areas include Company, Artificial Intelligence, Product Launches, Startups, and MCP.


  The Origin Wall catalog on APIs.io includes 1 Spectral governance ruleset.


  Origin Wall''s developer surface includes authentication, documentation, and 23 more developer resources.'
plans:
- name: Origin Wall Plans Pricing
  plan_count: 1
  slug: originwall-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Origin Wall Rate Limits
  slug: originwall-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Origin Wall API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: originwall-io-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 13.3
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 43.6
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Origin Wall Authentication
  slug: originwall-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Origin Wall Domain Security
  slug: originwall-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: ask-cited-question
  slug: originwall-io-ask-cited-question
  url: https://artifacts.apis.io/originwall-io/skills/originwall-io-ask-cited-question.md
- name: browse-launch-cases
  slug: originwall-io-browse-launch-cases
  url: https://artifacts.apis.io/originwall-io/skills/originwall-io-browse-launch-cases.md
slug: originwall-io
tags:
- Company
- Artificial Intelligence
- Product Launches
- Startups
- MCP
- Open Data
- Datasets
website: https://originwall.io/
---
