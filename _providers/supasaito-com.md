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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI‑driven marketing platform API documented at the Supasaito help center.
  name: Supasaito Platform API
  slug: supasaito-platform-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/supasaito-com/plans/supasaito-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supasaito-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/supasaito-com/llms/supasaito-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supasaito-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/supasaito-com/well-known/supasaito-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supasaito-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supasaito-com/hosts/supasaito-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supasaito-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/supasaito-com/vendors/supasaito-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supasaito-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supasaito.com/en/legal/platform/terms/
- group: operate
  title: ''
  type: Support
  url: https://supasaito.com/en/help/
- group: auth
  title: ''
  type: Security
  url: https://supasaito.com/en/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supasaito.com/en/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://supasaito.com/en/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://supasaito.com/en/media/
- group: start
  title: ''
  type: Login
  url: https://platform.supasaito.com/en/login
- group: other
  title: ''
  type: Leadership
  url: https://supasaito.com/en/company/team/igor-voroshilov/
- group: company
  title: ''
  type: Blog
  url: https://supasaito.com/en/media/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://supasaito.com/en/help/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supasaito
- group: auth
  href: https://artifacts.apis.io/supasaito-com/security/supasaito-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supasaito-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supasaito.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://supasaito.com/en/platform/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Supasaito株式会社 provides an AI‑driven marketing platform offering services such as B2B lead generation, SEO, AI‑powered search visibility, website audit, and global expansion tools. The platform combines AI agents, automation, and analytics to help businesses improve online presence, generate leads, and streamline marketing operations across multiple markets.
image: https://supasaito.com/brand/supasaito-v2/og-en.png
layout: provider
modified: '2026-11-26'
name: Supasaito株式会社
nav: Providers
network: true
overview: 'Supasaito株式会社 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Marketing, SEO, Web Development, B2B Lead Generation, and AI Search Visibility.


  Supasaito株式会社''s developer surface includes support, pricing, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Supasaito株式会社 Plans Pricing
  plan_count: 3
  slug: supasaito-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 24.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.39
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 24.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supasaito株式会社 Domain Security
  slug: supasaito-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supasaito-com
tags:
- AI Marketing
- SEO
- Web Development
- B2B Lead Generation
- AI Search Visibility
- Localization
- Webflow Migration
website: https://supasaito.com/
---
