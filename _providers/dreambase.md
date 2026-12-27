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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dreambase/plans/dreambase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreambase-plans-pricing.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dreambase.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dreambase.com/docs/supabase-auth
- group: company
  title: ''
  type: Blog
  url: https://dreambase.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://dreambase.com/changelog
- group: operate
  href: https://artifacts.apis.io/dreambase/changelog/dreambase-changelog.yml
  title: Dreambase changelog (structured)
  type: ChangeLog
  url: changelog/dreambase-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://dreambase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dreambase.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://app.dreambase.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://dreambase.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreambase.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreambase.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/dreambase/llms/dreambase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreambase-llms.txt
- group: auth
  href: https://artifacts.apis.io/dreambase/security/dreambase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dreambase-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://dreambase.com/legal/vulnerability
- group: auth
  href: https://artifacts.apis.io/dreambase/security/dreambase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreambase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreambase.com
- group: other
  href: https://artifacts.apis.io/dreambase/privacy/dreambase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreambase-privacy-policy.yml
created: '2026-07-17'
description: Dreambase is an AI-native analytics platform for Supabase. AI data agents connect to a Supabase project in one click via Supabase Auth, automatically detect the schema, and produce live dashboards, automated reports, and business insights without a separate data warehouse or a dedicated data team. An Analyst Agent builds and configures dashboards, ad-hoc reports enrich Supabase data with external sources, and Supabase Health Assessments scan projects for security, performance, and reliability issues with recommended fixes. Data sources beyond Postgres flow in through a plugin marketplace of MCP tools and REST APIs unified into cached datasets. Founded in 2024 and backed by a seed round led by Felicis with participation from Supabase executives.
image: https://framerusercontent.com/images/fgMgSw80nMFDR7BquNzNXt5ALC8.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.dreambase.com over HTTP.
  name: Dreambase MCP Server
  slug: dreambase
modified: '2026-07-18'
name: Dreambase
nav: Providers
network: true
overview: 'Dreambase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Business Intelligence, Supabase, and PostgreSQL.


  Dreambase''s developer surface includes documentation, getting-started guide, engineering blog, changelog, pricing, signup flow, support, and 11 more developer resources.'
plans:
- name: Dreambase Plans Pricing
  plan_count: 4
  slug: dreambase-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 27.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 23.8
  previous_composite: 29.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dreambase/dreambase-2026-07-25T212354.png
security:
- kind: domain-security
  name: Dreambase Domain Security
  slug: dreambase-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dreambase Vulnerability Disclosure
  slug: dreambase-vulnerability-disclosure
  summary_line: contact published
slug: dreambase
tags:
- Company
- Analytics
- Business Intelligence
- Supabase
- PostgreSQL
- Dashboards
- Data
- Artificial Intelligence
- Reporting
website: https://dreambase.com
---
