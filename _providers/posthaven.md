---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The theme API behind the phtheme command line tool, used to list and create themes and to upload, download and delete theme assets (Liquid templates, static assets, YAML config) on a Posthaven account
  name: Posthaven Theme API
  slug: posthaven-theme-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/posthaven/well-known/posthaven-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/posthaven-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://posthaven.com/terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.posthaven.com/
- group: commercial
  href: https://artifacts.apis.io/posthaven/plans/posthaven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/posthaven-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/posthaven/cli/posthaven-cli.yml
  title: ''
  type: CLI
  url: cli/posthaven-cli.yml
- group: other
  href: https://artifacts.apis.io/posthaven/hosts/posthaven-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/posthaven-hosts.yml
- group: build
  href: https://artifacts.apis.io/posthaven/integrations/posthaven-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/posthaven-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/posthaven/vendors/posthaven-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/posthaven-vendors.yml
- group: auth
  href: https://artifacts.apis.io/posthaven/security/posthaven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posthaven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://posthaven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theme-docs.posthaven.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://posthaven.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.posthaven.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.posthaven.com/posts.atom
- group: operate
  title: ''
  type: Support
  url: https://posthaven.com/help
- group: start
  title: ''
  type: SignUp
  url: https://posthaven.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://app.posthaven.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/372357
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/posthaven
- group: other
  title: ''
  type: ExitAssistance
  url: https://blog.posthaven.com/onwards-post-editing-options-export-and-an-update-on-our-next-theming-and-commenting-updates
created: '2026-12-23'
description: 'Posthaven is a paid, bootstrapped blogging platform (Posthaven, Inc.) built to outlive its founders: it pledges never to raise money, be acquired or shut down, and keeps blogs online in read-only archive mode once a year has been paid. Blogs are written by web or email, support contributors, email subscriptions, comments, custom domains and full HTML/CSS/Liquid theming. There is no public REST API; the developer surface is the Liquid theme reference and the first-party posthaven_theme Ruby CLI (phtheme), which uploads theme files with an account theme API key, plus an Atom feed on every blog.'
image: https://posthaven.com/banner.png
layout: provider
modified: '2026-12-23'
name: Posthaven
nav: Providers
network: true
overview: 'Posthaven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blogging, Publishing, Content Management, and Themes.


  Posthaven''s developer surface includes CLI, documentation, pricing, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Posthaven Plans Pricing
  plan_count: 2
  slug: posthaven-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Posthaven Rate Limits
  slug: posthaven-rate-limits
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Posthaven Domain Security
  slug: posthaven-domain-security
  summary_line: TLSv1.3 · DMARC
slug: posthaven
tags:
- Company
- Blogging
- Publishing
- Content Management
- Themes
- Liquid
- CLI
website: https://posthaven.com/
---
