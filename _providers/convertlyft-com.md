---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: Convertlyft Agentic Access
  operation_count: 105
  slug: convertlyft-com-agentic-access
  summary_line: 105 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://convertlyft.com
  baseurl_source: declared
  description: The Tools API from Convertlyft — 105 operation(s) for tools.
  name: Convertlyft Tools API
  slug: convertlyft-com-tools-api
artifact_total: 15
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.convertlyft.com/mcp
- group: agent
  href: https://artifacts.apis.io/convertlyft-com/agentic-access/convertlyft-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/convertlyft-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/convertlyft-com/rate-limits/convertlyft-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convertlyft-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convertlyft-com/plans/convertlyft-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convertlyft-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/rules/convertlyft-com-rules.yml
  title: ''
  type: Spectral
  url: rules/convertlyft-com-rules.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/json-ld/convertlyft-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convertlyft-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/convertlyft-com/vocabulary/convertlyft-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convertlyft-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convertlyft-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/data-model/convertlyft-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convertlyft-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/convertlyft-com/cli/convertlyft-com-cli.yml
  title: ''
  type: CLI
  url: cli/convertlyft-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/convertlyft-com/changelog/convertlyft-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/convertlyft-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/conventions/convertlyft-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/convertlyft-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/conventions/convertlyft-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convertlyft-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convertlyft-com/scopes/convertlyft-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/convertlyft-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/convertlyft-com/lifecycle/convertlyft-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/convertlyft-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/lifecycle/convertlyft-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convertlyft-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/errors/convertlyft-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convertlyft-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convertlyft-com/conformance/convertlyft-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convertlyft-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/convertlyft-com/overlays/convertlyft-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/convertlyft-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/convertlyft-com/llms/convertlyft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convertlyft-com-llms.txt
- group: build
  href: https://artifacts.apis.io/convertlyft-com/mcp/convertlyft-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/convertlyft-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/convertlyft-com/well-known/convertlyft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convertlyft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/convertlyft-com/hosts/convertlyft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convertlyft-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/convertlyft-com/integrations/convertlyft-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convertlyft-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convertlyft-com/vendors/convertlyft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convertlyft-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/convertlyft-com/packages/convertlyft-com-packages.yml
  title: ''
  type: SDKs
  url: packages/convertlyft-com-packages.yml
- group: build
  href: https://artifacts.apis.io/convertlyft-com/packages/convertlyft-com-packages.yml
  title: ''
  type: Packages
  url: packages/convertlyft-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/convertlyft-com/authentication/convertlyft-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convertlyft-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convertlyft-com/security/convertlyft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convertlyft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convertlyft.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://convertlyft.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://convertlyft.com/developers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://convertlyft.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://convertlyft.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Convertlyft
- group: commercial
  title: ''
  type: Pricing
  url: https://convertlyft.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://convertlyft.com/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convertlyft.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convertlyft.com/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://convertlyft.com/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://convertlyft.com/subprocessors
- group: build
  title: ''
  type: Plugins
  url: https://convertlyft.com/plugins
- group: commercial
  href: https://artifacts.apis.io/convertlyft-com/terms/convertlyft-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convertlyft-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convertlyft-com/privacy/convertlyft-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convertlyft-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convertlyft-com/eligibility/convertlyft-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convertlyft-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/convertlyft-com/data-license/convertlyft-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convertlyft-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/convertlyft/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://convertlyft.com/.well-known/skills/index.json
created: '2026-11-04'
description: Convertlyft (Convertlyft LLC, Dubai, United Arab Emirates) is web analytics with SEO in one that shows why website visitors don't buy and what to change. A single script tracks every visit unsampled, combining funnels, session replays, heatmaps, rage and dead clicks, JavaScript error tracking, Core Web Vitals from real visits, keyword rank tracking, a site audit crawler, Google Search Console data and SEO content briefs, then ranks suggested to-dos. It publishes a developer API with an OpenAPI contract, an MCP server at mcp.convertlyft.com for AI apps, agent skills on GitHub, and Shopify and WordPress plugins.
image: https://convertlyft.com/assets/og/home.png
jsonld:
- class_count: 1
  name: Convertlyft Com Context
  property_count: 6
  slug: convertlyft-com-context
layout: provider
mcp_servers:
- description: ''
  name: Convertlyft MCP Server
  slug: mcp
modified: '2026-11-04'
name: Convertlyft
nav: Providers
network: true
overview: 'Convertlyft publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Company, Web Analytics, Conversion Rate Optimization, Session Replay, and Heatmaps.


  The Convertlyft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Convertlyft''s developer surface includes CLI, changelog, authentication, documentation, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Convertlyft Plans Pricing
  plan_count: 9
  slug: convertlyft-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Convertlyft Rate Limits
  slug: convertlyft-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Convertlyft API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: convertlyft-com-rules
scopes:
- name: Convertlyft Scopes
  scope_count: 18
  slug: convertlyft-com-scopes
  summary_line: 18 scopes
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.7
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 59.0
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Convertlyft Authentication
  slug: convertlyft-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Convertlyft Domain Security
  slug: convertlyft-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: convertlyft-auditing-site-seo
  slug: convertlyft-auditing-site-seo
  url: https://artifacts.apis.io/convertlyft-com/skills/convertlyft-auditing-site-seo.md
- name: convertlyft-diagnosing-conversion-drops
  slug: convertlyft-diagnosing-conversion-drops
  url: https://artifacts.apis.io/convertlyft-com/skills/convertlyft-diagnosing-conversion-drops.md
- name: convertlyft-fixing-production-errors
  slug: convertlyft-fixing-production-errors
  url: https://artifacts.apis.io/convertlyft-com/skills/convertlyft-fixing-production-errors.md
- name: convertlyft-getting-started-with-convertlyft
  slug: convertlyft-getting-started-with-convertlyft
  url: https://artifacts.apis.io/convertlyft-com/skills/convertlyft-getting-started-with-convertlyft.md
- name: convertlyft-watching-session-replays
  slug: convertlyft-watching-session-replays
  url: https://artifacts.apis.io/convertlyft-com/skills/convertlyft-watching-session-replays.md
slug: convertlyft-com
tags:
- Company
- Web Analytics
- Conversion Rate Optimization
- Session Replay
- Heatmaps
- SEO
- Error Tracking
- MCP
website: https://convertlyft.com/
---
