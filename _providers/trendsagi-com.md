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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 7
  name: TrendsAGI Agentic Access
  operation_count: 116
  slug: trendsagi-com-agentic-access
  summary_line: 116 operations · 57 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Ads Integrations API from TrendsAGI — 32 operation(s) for ads integrations.
  name: TrendsAGI Ads Integrations API
  slug: trendsagi-com-ads-integrations-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Agent Guardrails API from TrendsAGI — 1 operation(s) for agent guardrails.
  name: TrendsAGI Agent Guardrails API
  slug: trendsagi-com-agent-guardrails-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Agents API from TrendsAGI — 4 operation(s) for agents.
  name: TrendsAGI Agents API
  slug: trendsagi-com-agents-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Configuration API from TrendsAGI — 3 operation(s) for configuration.
  name: TrendsAGI Configuration API
  slug: trendsagi-com-configuration-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Context Injection API from TrendsAGI — 8 operation(s) for context injection.
  name: TrendsAGI Context Injection API
  slug: trendsagi-com-context-injection-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Export API from TrendsAGI — 6 operation(s) for export.
  name: TrendsAGI Export API
  slug: trendsagi-com-export-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Integrations API from TrendsAGI — 45 operation(s) for integrations.
  name: TrendsAGI Integrations API
  slug: trendsagi-com-integrations-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Public API from TrendsAGI — 1 operation(s) for public.
  name: TrendsAGI Public API
  slug: trendsagi-com-public-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Recommendations API from TrendsAGI — 2 operation(s) for recommendations.
  name: TrendsAGI Recommendations API
  slug: trendsagi-com-recommendations-api
- baseURL: https://api.trendsagi.com
  baseurl_source: declared
  description: The Signal Discovery API from TrendsAGI — 8 operation(s) for signal discovery.
  name: TrendsAGI Signal Discovery API
  slug: trendsagi-com-signal-discovery-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/trendsagi-com/capabilities/trendsagi-com-capability-edges.yml
  title: TrendsAGI Business Capability Map
  type: CapabilityMap
  url: capabilities/trendsagi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trendsagi-com/agentic-access/trendsagi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trendsagi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trendsagi-com/plans/trendsagi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trendsagi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/rules/trendsagi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trendsagi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/vocabulary/trendsagi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trendsagi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trendsagi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/trendsagi-com/cli/trendsagi-com-cli.yml
  title: ''
  type: CLI
  url: cli/trendsagi-com-cli.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/conventions/trendsagi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trendsagi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/conventions/trendsagi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trendsagi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trendsagi-com/authentication/trendsagi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trendsagi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/errors/trendsagi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trendsagi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trendsagi-com/conformance/trendsagi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trendsagi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trendsagi-com/llms/trendsagi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trendsagi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trendsagi-com/well-known/trendsagi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trendsagi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/trendsagi-com/well-known/trendsagi-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trendsagi-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/trendsagi-com/well-known/trendsagi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trendsagi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trendsagi-com/hosts/trendsagi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trendsagi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trendsagi-com/vendors/trendsagi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trendsagi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/trendsagi-com/packages/trendsagi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/trendsagi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/trendsagi-com/packages/trendsagi-com-packages.yml
  title: ''
  type: Packages
  url: packages/trendsagi-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://trendsagi.com/api-docs/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trendsagi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://trendsagi.com/status
- group: auth
  title: ''
  type: Security
  url: https://trendsagi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trendsagi.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://trendsagi.com/press
- group: start
  title: ''
  type: Login
  url: https://trendsagi.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://trendsagi.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://trendsagi.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://trendsagi.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://trendsagi.com/api-docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://trendsagi.com/api-docs/integrations/ads-executors
- group: auth
  href: https://artifacts.apis.io/trendsagi-com/security/trendsagi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trendsagi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trendsagi-com/security/trendsagi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trendsagi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trendsagi.com/
created: '2026-11-26'
description: TrendsAGI provides live trend intelligence for paid media teams, delivering real‑time updates on audience and keyword performance across major advertising platforms such as Google Ads, Meta Ads, TikTok, LinkedIn, Microsoft, Snapchat, and Pinterest. The service helps marketers stay ahead of market shifts, optimize campaigns, and uncover emerging opportunities through continuous trend monitoring and analysis.
image: https://trendsagi.com/og-image-2026-10-31.png
layout: provider
modified: '2026-11-26'
name: TrendsAGI
nav: Providers
network: true
overview: 'TrendsAGI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ads Integrations API, Agent Guardrails API, Agents API, and 7 more. Tagged areas include Company, Advertising, Trend Intelligence, Marketing, and Real-Time Data.


  The TrendsAGI catalog on APIs.io includes 1 Spectral governance ruleset.


  TrendsAGI''s developer surface includes CLI, authentication, documentation, changelog, engineering blog, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: TrendsAGI Plans Pricing
  plan_count: 3
  slug: trendsagi-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TrendsAGI API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: trendsagi-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 52.1
    developer_ergonomics: 59.9
    discoverability: 85.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: TrendsAGI Authentication
  slug: trendsagi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TrendsAGI Domain Security
  slug: trendsagi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TrendsAGI Vulnerability Disclosure
  slug: trendsagi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: trendsagi-com-export-run-export
  slug: trendsagi-com-export-run-export
  url: https://artifacts.apis.io/trendsagi-com/skills/trendsagi-com-export-run-export.md
- name: trendsagi-com-recommendations-workflow
  slug: trendsagi-com-recommendations-workflow
  url: https://artifacts.apis.io/trendsagi-com/skills/trendsagi-com-recommendations-workflow.md
- name: trendsagi-com-run-query-and-tool
  slug: trendsagi-com-run-query-and-tool
  url: https://artifacts.apis.io/trendsagi-com/skills/trendsagi-com-run-query-and-tool.md
- name: trendsagi-com-shopify-integration-setup
  slug: trendsagi-com-shopify-integration-setup
  url: https://artifacts.apis.io/trendsagi-com/skills/trendsagi-com-shopify-integration-setup.md
- name: trendsagi-com-sync-ads
  slug: trendsagi-com-sync-ads
  url: https://artifacts.apis.io/trendsagi-com/skills/trendsagi-com-sync-ads.md
slug: trendsagi-com
tags:
- Company
- Advertising
- Trend Intelligence
- Marketing
- Real-Time Data
website: https://trendsagi.com/
---
