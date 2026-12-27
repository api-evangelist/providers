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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Collimer''s remote Model Context Protocol server (streamable HTTP) exposing the AI-visibility work loop — brands, scans, audits, recommendations, article drafts and publishing — to MCP clients such as '
  name: Collimer MCP Server
  slug: collimer-mcp-server
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/collimer-com/plans/collimer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collimer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/collimer-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/collimer-com/changelog/collimer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/collimer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/conventions/collimer-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/collimer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/conventions/collimer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collimer-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/collimer-com/authentication/collimer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/collimer-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/collimer-com/scopes/collimer-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/collimer-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/lifecycle/collimer-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/collimer-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/errors/collimer-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/collimer-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/errors/collimer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collimer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collimer-com/conformance/collimer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collimer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/collimer-com/llms/collimer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collimer-com-llms.txt
- group: build
  href: https://artifacts.apis.io/collimer-com/mcp/collimer-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/collimer-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collimer-com/well-known/collimer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collimer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/collimer-com/hosts/collimer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collimer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/collimer-com/vendors/collimer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collimer-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/collimer-com/packages/collimer-com-packages.yml
  title: ''
  type: SDKs
  url: packages/collimer-com-packages.yml
- group: build
  href: https://artifacts.apis.io/collimer-com/packages/collimer-com-packages.yml
  title: ''
  type: Packages
  url: packages/collimer-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/collimer-com/security/collimer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collimer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collimer.com/
- group: start
  title: ''
  type: Login
  url: https://app.collimer.com/users/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collimer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collimer.com/privacy
- group: commercial
  href: https://artifacts.apis.io/collimer-com/terms/collimer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collimer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collimer-com/privacy/collimer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collimer-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/collimer-com/ai-preferences/collimer-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collimer-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collimer-com/data-license/collimer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collimer-com-data-license.yml
created: '2026-11-04'
description: Collimer is an AI-visibility (generative engine optimization, GEO) audit platform built by Sandcastle Labs, a Denver agency and software studio. It scans what AI assistants such as ChatGPT, Claude, Gemini, Perplexity and Grok say when buyers ask real buying questions, collimates repeated probes into a calibrated AI Visibility Score (0-100) with a confidence interval, hands back a ranked worklist of content fixes, and re-scans to verify the fix moved the score. It offers a free no-signup scan and a fixed-price 90-day GEO Sprint engagement.
image: https://collimer.com/og-default.png
layout: provider
mcp_servers:
- description: ''
  name: Collimer MCP Server
  slug: mcp
modified: '2026-11-04'
name: Collimer
nav: Providers
network: true
overview: 'Collimer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, Generative Engine Optimization, SEO, and Marketing.


  Collimer''s developer surface includes changelog, authentication, and 25 more developer resources.'
plans:
- name: Collimer Plans Pricing
  plan_count: 2
  slug: collimer-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Collimer Rate Limits
  slug: collimer-com-rate-limits
scopes:
- name: Collimer Scopes
  scope_count: 13
  slug: collimer-com-scopes
  summary_line: 13 scopes
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 28.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Collimer Authentication
  slug: collimer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Collimer Domain Security
  slug: collimer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: audit-and-verify-recommendations
  slug: collimer-com-audit-and-verify-recommendations
  url: https://artifacts.apis.io/collimer-com/skills/collimer-com-audit-and-verify-recommendations.md
- name: draft-review-and-publish-an-article
  slug: collimer-com-draft-review-and-publish-an-article
  url: https://artifacts.apis.io/collimer-com/skills/collimer-com-draft-review-and-publish-an-article.md
- name: run-a-visibility-scan
  slug: collimer-com-run-a-visibility-scan
  url: https://artifacts.apis.io/collimer-com/skills/collimer-com-run-a-visibility-scan.md
slug: collimer-com
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- SEO
- Marketing
- Analytics
- AI Search
website: https://collimer.com/
---
