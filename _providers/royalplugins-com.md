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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Royal Plugins Agentic Access
  operation_count: 1
  slug: royalplugins-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Marketing-site public API providing scan tools, badges, and a rate‑limited fetch proxy.
  name: Royal Plugins Public API
  slug: royal-plugins-public-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/royalplugins-com/agentic-access/royalplugins-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/royalplugins-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/royalplugins-com/plans/royalplugins-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/royalplugins-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/royalplugins-com/rules/royalplugins-com-rules.yml
  title: ''
  type: Spectral
  url: rules/royalplugins-com-rules.yml
- group: design
  href: https://artifacts.apis.io/royalplugins-com/vocabulary/royalplugins-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/royalplugins-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/royalplugins-com/authentication/royalplugins-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/royalplugins-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/royalplugins-com/errors/royalplugins-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/royalplugins-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/royalplugins-com/conformance/royalplugins-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/royalplugins-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/royalplugins-com/llms/royalplugins-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/royalplugins-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/royalplugins-com/well-known/royalplugins-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/royalplugins-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/royalplugins-com/hosts/royalplugins-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/royalplugins-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/royalplugins-com/vendors/royalplugins-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/royalplugins-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://royalplugins.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://royalplugins.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/royalplugins
- group: operate
  title: ''
  type: ChangeLog
  url: https://royalplugins.com/royal-mcp/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://royalplugins.com/support/royal-mcp/oauth-connector-deep-dive
- group: docs
  title: ''
  type: APIReference
  url: https://royalplugins.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/royalplugins-com/security/royalplugins-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/royalplugins-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://royalplugins.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://royalplugins.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://royalplugins.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://royalplugins.com/support/
created: '2026-11-24'
description: Royal Plugins provides a suite of premium WordPress plugins covering security, SEO, performance, backups, forms, affiliate management, AI integration and email delivery. Their products include GuardPress, SEObolt, SiteVault, ForgeCache, FormForge, Royal Links, Royal Affiliates, Royal MCP, Royal SMTP and more. The company targets website owners, agencies and developers seeking comprehensive, easy‑to‑install solutions that keep WordPress sites secure, fast and compliant.
image: https://royalplugins.com/og-image.png
layout: provider
modified: '2026-11-24'
name: Royal Plugins
nav: Providers
network: true
overview: 'Royal Plugins is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, WordPress, Plugins, Security, and SEO.


  The Royal Plugins catalog on APIs.io includes 1 Spectral governance ruleset.


  Royal Plugins'' developer surface includes authentication, changelog, getting-started guide, API reference, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Royal Plugins Plans Pricing
  plan_count: 10
  slug: royalplugins-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Royal Plugins API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: royalplugins-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.8
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Royal Plugins Authentication
  slug: royalplugins-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Royal Plugins Domain Security
  slug: royalplugins-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: royalplugins-com
tags:
- Company
- WordPress
- Plugins
- Security
- SEO
- Performance
website: https://royalplugins.com/
---
