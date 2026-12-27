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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cookie Free Analytics Agentic Access
  operation_count: 8
  slug: cookiefreeanalytics-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.cookiefreeanalytics.com
  baseurl_source: declared
  description: The Sites API from Cookie Free Analytics — 8 operation(s) for sites.
  name: Cookie Free Analytics Sites API
  slug: cookiefreeanalytics-com-sites-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/cookiefreeanalytics-com/vocabulary/cookiefreeanalytics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cookiefreeanalytics-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cookiefreeanalytics-com/agentic-access/cookiefreeanalytics-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cookiefreeanalytics-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cookiefreeanalytics-com/rate-limits/cookiefreeanalytics-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cookiefreeanalytics-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cookiefreeanalytics-com/plans/cookiefreeanalytics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cookiefreeanalytics-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cookiefreeanalytics-com/rules/cookiefreeanalytics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cookiefreeanalytics-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/cookiefreeanalytics-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/cookiefreeanalytics-com/changelog/cookiefreeanalytics-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cookiefreeanalytics-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/cookiefreeanalytics-com/conventions/cookiefreeanalytics-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cookiefreeanalytics-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/scopes/cookiefreeanalytics-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cookiefreeanalytics-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/cookiefreeanalytics-com/lifecycle/cookiefreeanalytics-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cookiefreeanalytics-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cookiefreeanalytics-com/conformance/cookiefreeanalytics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cookiefreeanalytics-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cookiefreeanalytics-com/overlays/cookiefreeanalytics-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cookiefreeanalytics-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cookiefreeanalytics-com/llms/cookiefreeanalytics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookiefreeanalytics-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cookiefreeanalytics-com/mcp/cookiefreeanalytics-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cookiefreeanalytics-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cookiefreeanalytics-com/mcp/cookiefreeanalytics-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cookiefreeanalytics-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/well-known/cookiefreeanalytics-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cookiefreeanalytics-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/well-known/cookiefreeanalytics-com-cookiefreeanalytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cookiefreeanalytics-com-cookiefreeanalytics-security.txt
- group: agent
  href: https://artifacts.apis.io/cookiefreeanalytics-com/well-known/cookiefreeanalytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cookiefreeanalytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cookiefreeanalytics-com/hosts/cookiefreeanalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cookiefreeanalytics-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cookiefreeanalytics-com/integrations/cookiefreeanalytics-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cookiefreeanalytics-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cookiefreeanalytics-com/vendors/cookiefreeanalytics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cookiefreeanalytics-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cookiefreeanalytics-com/packages/cookiefreeanalytics-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cookiefreeanalytics-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cookiefreeanalytics-com/packages/cookiefreeanalytics-com-packages.yml
  title: ''
  type: Packages
  url: packages/cookiefreeanalytics-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/authentication/cookiefreeanalytics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cookiefreeanalytics-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/security/cookiefreeanalytics-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cookiefreeanalytics-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cookiefreeanalytics-com/security/cookiefreeanalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookiefreeanalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cookiefreeanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cookiefreeanalytics.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.cookiefreeanalytics.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://www.cookiefreeanalytics.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cookiefreeanalytics.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cookiefreeanalytics.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cookiefreeanalytics.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.cookiefreeanalytics.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cookiefreeanalytics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cookiefreeanalytics.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.cookiefreeanalytics.com/security
- group: agent
  title: ''
  type: LlmsTxt
  url: https://www.cookiefreeanalytics.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cookiefreeanalytics-com/terms/cookiefreeanalytics-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cookiefreeanalytics-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cookiefreeanalytics-com/privacy/cookiefreeanalytics-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cookiefreeanalytics-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cookiefreeanalytics-com/eligibility/cookiefreeanalytics-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cookiefreeanalytics-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cookiefreeanalytics-com/ai-preferences/cookiefreeanalytics-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cookiefreeanalytics-com-ai-preferences.yml
created: '2026-11-04'
description: Cookie Free Analytics is an EU-made and EU-hosted, cookie-free website analytics service operated by Prestons Creek Capital (Netherlands, KvK 42139404). A single first-party script under 1 KB records pageviews, sources, campaigns and named goals without cookies, so visits still count after a cookie-banner Reject. It offers a free Hobby plan and paid Starter and Growth plans from EUR 4 a month, Watch uptime monitoring, a read-only REST API (Bearer token, 60 reads per minute) and a hosted MCP server that returns dashboard aggregates to AI assistants.
image: https://www.cookiefreeanalytics.com/og-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.cookiefreeanalytics.com over streamable HTTP requiring OAuth; 13 tools listed.
  name: Cookie Free Analytics MCP
  slug: com-cookiefreeanalytics-mcp
modified: '2026-11-04'
name: Cookie Free Analytics
nav: Providers
network: true
overview: 'Cookie Free Analytics publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Sites API. Tagged areas include Company, Analytics, Web Analytics, Privacy, and Cookieless.


  The Cookie Free Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Cookie Free Analytics'' developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Cookie Free Analytics Plans Pricing
  plan_count: 3
  slug: cookiefreeanalytics-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Cookie Free Analytics Rate Limits
  slug: cookiefreeanalytics-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Cookie Free Analytics API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: cookiefreeanalytics-com-rules
scopes:
- name: Cookie Free Analytics Scopes
  scope_count: 2
  slug: cookiefreeanalytics-com-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 53.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.32
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 45.7
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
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
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cookie Free Analytics Authentication
  slug: cookiefreeanalytics-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cookie Free Analytics Domain Security
  slug: cookiefreeanalytics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cookie Free Analytics Vulnerability Disclosure
  slug: cookiefreeanalytics-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: funnel-and-live
  slug: cookiefreeanalytics-com-funnel-and-live
  url: https://artifacts.apis.io/cookiefreeanalytics-com/skills/cookiefreeanalytics-com-funnel-and-live.md
- name: traffic-after-deploy
  slug: cookiefreeanalytics-com-traffic-after-deploy
  url: https://artifacts.apis.io/cookiefreeanalytics-com/skills/cookiefreeanalytics-com-traffic-after-deploy.md
- name: uptime-check
  slug: cookiefreeanalytics-com-uptime-check
  url: https://artifacts.apis.io/cookiefreeanalytics-com/skills/cookiefreeanalytics-com-uptime-check.md
slug: cookiefreeanalytics-com
tags:
- Company
- Analytics
- Web Analytics
- Privacy
- Cookieless
- GDPR
- MCP
- Uptime Monitoring
website: https://www.cookiefreeanalytics.com/
---
