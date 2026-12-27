---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com amazon API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com amazon API
  slug: amazon-api
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com core API as documented publicly: 24 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com core API
  slug: core-api
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com tiktok API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com tiktok API
  slug: tiktok-api
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com walmart API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com walmart API
  slug: walmart-api
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com yelp API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com yelp API
  slug: yelp-api
- baseURL: https://api.hasdata.com
  baseurl_source: declared
  description: 'hasdata-com youtube API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: hasdata-com youtube API
  slug: youtube-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/hasdata-com/capabilities/hasdata-com-capability-edges.yml
  title: hasdata-com Business Capability Map
  type: CapabilityMap
  url: capabilities/hasdata-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/hasdata-com/rules/hasdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hasdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hasdata-com/vocabulary/hasdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hasdata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hasdata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/hasdata-com/cli/hasdata-com-cli.yml
  title: ''
  type: CLI
  url: cli/hasdata-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/hasdata-com/authentication/hasdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hasdata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hasdata-com/errors/hasdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hasdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hasdata-com/conformance/hasdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hasdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hasdata-com/llms/hasdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hasdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hasdata-com/a2a/hasdata-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hasdata-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/hasdata-com/mcp/hasdata-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hasdata-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hasdata-com/mcp/hasdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hasdata-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hasdata-com/well-known/hasdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hasdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hasdata-com/hosts/hasdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hasdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hasdata-com/vendors/hasdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hasdata-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HasData
- group: start
  title: ''
  type: Login
  url: http://app.hasdata.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.hasdata.com/sign-up
- group: auth
  href: https://artifacts.apis.io/hasdata-com/security/hasdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hasdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hasdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hasdata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hasdata.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hasdata.com/quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://hasdata.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.hasdata.com/basics/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hasdata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hasdata.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hasdata-com/terms/hasdata-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hasdata-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hasdata-com/privacy/hasdata-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hasdata-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hasdata-com/eligibility/hasdata-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hasdata-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hasdata-com/ai-preferences/hasdata-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hasdata-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hasdata-com/data-license/hasdata-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hasdata-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasdata/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasdata/trend-radar-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasdata/hasdata-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasdata/hasdata-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hasdata/hasdata-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hasdata.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.hasdata.com/.well-known/skills/index.json
created: '2026-10-29'
description: HasData provides a web scraping service for data pipelines and AI, offering a suite of APIs that transform any URL into structured JSON or Markdown. The platform includes specialized APIs for Google SERP, Maps, News, Amazon, Zillow, and more, with pricing per 1k requests. It supports no‑code scrapers, MCP servers for LLM integration, and a CLI tool. Users can get started quickly via a quickstart guide, and the service handles proxies, rendering, and retries automatically.
image: https://hasdata.com/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.hasdata.com.
  name: hasdata-com MCP Server
  slug: hasdata-com-mcp-yml
modified: '2026-10-29'
name: hasdata-com
nav: Providers
network: true
overview: 'hasdata-com is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including amazon API, core API, tiktok API, and 3 more. Tagged areas include Web Scraping, Data Pipeline, Artificial Intelligence, and Automation.


  The hasdata-com catalog on APIs.io includes 1 Spectral governance ruleset.


  hasdata-com''s developer surface includes CLI, authentication, signup flow, documentation, API reference, getting-started guide, engineering blog, and 32 more developer resources.'
random_paper: 10
rate_limits:
- limit_count: 0
  name: hasdata-com Rate Limits
  slug: hasdata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: hasdata-com API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: hasdata-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 33.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.71
  coverage:
    artifact_dirs: 36
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 57.4
    discoverability: 71.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/hasdata-com/hasdata-com-2026-11-03T133229.png
security:
- kind: authentication
  name: hasdata-com Authentication
  slug: hasdata-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hasdata-com Domain Security
  slug: hasdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hasdata-com-hasdata-cli
  slug: hasdata-com-hasdata-cli
  url: https://artifacts.apis.io/hasdata-com/skills/hasdata-com-hasdata-cli.md
- name: hasdata-com-hasdata
  slug: hasdata-com-hasdata
  url: https://artifacts.apis.io/hasdata-com/skills/hasdata-com-hasdata.md
slug: hasdata-com
tags:
- Web Scraping
- Data Pipeline
- Artificial Intelligence
- Automation
website: https://hasdata.com/
---
