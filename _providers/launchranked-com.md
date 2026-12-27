---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for LaunchRanked, enabling programmatic access to product listings, SEO insights, and directory submissions.
  name: LaunchRanked API
  slug: launchranked-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/launchranked-com/plans/launchranked-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchranked-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/launchranked-com/llms/launchranked-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchranked-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/launchranked-com/well-known/launchranked-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchranked-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchranked-com/hosts/launchranked-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launchranked-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchranked-com/vendors/launchranked-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/launchranked-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchranked.com/terms
- group: operate
  title: ''
  type: Support
  url: https://launchranked.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchranked.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://launchranked.com/pricing
- group: start
  title: ''
  type: Login
  url: https://launchranked.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://launchranked.com/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://launchranked.com/glossary/changelog
- group: company
  title: ''
  type: Blog
  url: https://launchranked.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://launchranked.com/blog/robots-txt-llms-txt-ai-crawlers
- group: auth
  href: https://artifacts.apis.io/launchranked-com/security/launchranked-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchranked-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchranked.com/
coverage:
  checked: '2026-11-15'
  detail: Developer API documentation is only available as JavaScript‑rendered pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://launchranked.com/launch-guides/developer-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: LaunchRanked provides a platform for startups to launch products, gain SEO visibility, and get cited by AI. It offers tools for automated SEO, content creation, directory submissions, and AI‑driven market research. Users can launch for free, upgrade to paid plans for advanced features, and access a suite of AI tools to improve rankings and generate content.
image: https://launchranked.com/opengraph-image?v=2
layout: provider
modified: '2026-11-14'
name: LaunchRanked
nav: Providers
network: true
overview: 'LaunchRanked is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Launch, SEO, Directory Submission, AI Visibility, and Startup Tools.


  LaunchRanked''s developer surface includes support, pricing, documentation, changelog, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: LaunchRanked Plans Pricing
  plan_count: 5
  slug: launchranked-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 26.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchranked-com/launchranked-com-2026-12-08T224023.png
security:
- kind: domain-security
  name: LaunchRanked Domain Security
  slug: launchranked-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: launchranked-com
tags:
- Product Launch
- SEO
- Directory Submission
- AI Visibility
- Startup Tools
website: https://launchranked.com/
---
