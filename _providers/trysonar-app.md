---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 1
  name: Sonar Agentic Access
  operation_count: 82
  slug: trysonar-app-agentic-access
  summary_line: 82 operations · 39 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Competitors' Meta ads and public TikTok videos, AI ad analysis, organic scripts and the saved-ad vault (Indie or Agency plan; lookups and changes need a write-scope key; a daily lookup allowance appli
  name: Sonar Ad Spy API
  slug: trysonar-app-ad-spy-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: App lookup, search, scoring, and reviews
  name: Sonar Apps API
  slug: trysonar-app-apps-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Store top charts with day-over-day movement
  name: Sonar Charts API
  slug: trysonar-app-charts-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Keyword research, difficulty, and suggestions
  name: Sonar Keywords API
  slug: trysonar-app-keywords-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Screenshot Studio — agents author app-store screenshot sets as layout JSON, humans fine-tune the same sets in the dashboard (feature-flag gated; mutations under the Write tag)
  name: Sonar Screenshots API
  slug: trysonar-app-screenshots-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Your tracked apps, keywords, rankings, and competitors (Indie or Agency plan)
  name: Sonar Workspace API
  slug: trysonar-app-workspace-api
- baseURL: https://api.trysonar.app
  baseurl_source: declared
  description: Mutate your workspace — create products, track keywords/competitors, notes, scans, alerts, App Store review replies (Indie or Agency plan + write-scope key)
  name: Sonar Write API
  slug: trysonar-app-write-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/trysonar-app/capabilities/trysonar-app-capability-edges.yml
  title: Sonar Business Capability Map
  type: CapabilityMap
  url: capabilities/trysonar-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trysonar-app/agentic-access/trysonar-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trysonar-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trysonar-app/plans/trysonar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trysonar-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/rules/trysonar-app-rules.yml
  title: ''
  type: Spectral
  url: rules/trysonar-app-rules.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/json-ld/trysonar-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trysonar-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/trysonar-app/vocabulary/trysonar-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trysonar-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trysonar-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/data-model/trysonar-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trysonar-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/trysonar-app/cli/trysonar-app-cli.yml
  title: ''
  type: CLI
  url: cli/trysonar-app-cli.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/conventions/trysonar-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trysonar-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/conventions/trysonar-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trysonar-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trysonar-app/authentication/trysonar-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trysonar-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/errors/trysonar-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trysonar-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trysonar-app/conformance/trysonar-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trysonar-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trysonar-app/llms/trysonar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trysonar-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/trysonar-app/mcp/trysonar-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trysonar-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trysonar-app/well-known/trysonar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trysonar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/trysonar-app/hosts/trysonar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trysonar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/trysonar-app/vendors/trysonar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trysonar-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/trysonar-app/packages/trysonar-app-packages.yml
  title: ''
  type: SDKs
  url: packages/trysonar-app-packages.yml
- group: build
  href: https://artifacts.apis.io/trysonar-app/packages/trysonar-app-packages.yml
  title: ''
  type: Packages
  url: packages/trysonar-app-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://trysonar.app/docs/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trysonar
- group: auth
  href: https://artifacts.apis.io/trysonar-app/security/trysonar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trysonar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trysonar.app/
- group: docs
  title: ''
  type: Documentation
  url: https://trysonar.app/docs
- group: company
  title: ''
  type: Blog
  url: https://trysonar.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://trysonar.app/changelog
- group: operate
  title: ''
  type: Support
  url: https://trysonar.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trysonar.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trysonar.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://trysonar.app/sign-up
- group: start
  title: ''
  type: Login
  url: https://trysonar.app/sign-in
created: '2026-11-27'
description: Sonar is an agentic ASO tool for the App Store and Google Play, helping app developers increase downloads by providing keyword data, ranking tracking, and automated optimization. The platform offers a dashboard, AI‑driven insights, and a suite of tools such as keyword generators, rank trackers, and screenshot generators, all aimed at improving app store visibility and performance.
image: https://trysonar.app/opengraph-image?990c8c2f63268107
json_schemas:
- name: App
  property_count: 7
  slug: trysonar-app-app
- name: Keyword
  property_count: 16
  slug: trysonar-app-keyword
- name: ReviewReply
  property_count: 15
  slug: trysonar-app-review-reply
- name: ReviewResponderSettings
  property_count: 12
  slug: trysonar-app-review-responder-settings
- name: StaleMeta
  property_count: 6
  slug: trysonar-app-stale-meta
jsonld:
- class_count: 7
  name: Trysonar App Context
  property_count: 52
  slug: trysonar-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at trysonar.app requiring an API key.
  name: Sonar MCP Server
  slug: trysonar-app-mcp-yml
modified: '2026-11-27'
name: Sonar
nav: Providers
network: true
overview: 'Sonar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ad Spy API, Apps API, Charts API, and 4 more. Tagged areas include Company, ASO, Mobile, SEO, and Analytics.


  The Sonar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sonar''s developer surface includes CLI, authentication, getting-started guide, documentation, engineering blog, changelog, support, and 26 more developer resources.'
plans:
- name: Sonar Plans Pricing
  plan_count: 13
  slug: trysonar-app-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Sonar API Rules
  rule_count: 71
  severity_counts:
    error: 61
    hint: 0
    info: 4
    warn: 6
  slug: trysonar-app-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.4
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 19.0
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Sonar Authentication
  slug: trysonar-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sonar Domain Security
  slug: trysonar-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: trysonar-app-ad-spy-workflow
  slug: trysonar-app-ad-spy-workflow
  url: https://artifacts.apis.io/trysonar-app/skills/trysonar-app-ad-spy-workflow.md
- name: trysonar-app-write-product-and-keywords
  slug: trysonar-app-write-product-and-keywords
  url: https://artifacts.apis.io/trysonar-app/skills/trysonar-app-write-product-and-keywords.md
slug: trysonar-app
tags:
- Company
- ASO
- Mobile
- SEO
- Analytics
- Artificial Intelligence
website: https://trysonar.app/
---
