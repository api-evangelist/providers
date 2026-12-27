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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Marketing platform API for financial advisors, providing endpoints for campaigns, contacts, and analytics.
  name: Snappy Kraken API
  slug: snappy-kraken-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snappy-kraken/plans/snappy-kraken-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snappy-kraken-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/snappy-kraken/llms/snappy-kraken-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snappy-kraken-llms.txt
- group: other
  href: https://artifacts.apis.io/snappy-kraken/hosts/snappy-kraken-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snappy-kraken-hosts.yml
- group: other
  href: https://artifacts.apis.io/snappy-kraken/vendors/snappy-kraken-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snappy-kraken-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.snappykraken.com/support/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snappykraken.com/privacy-policy?hsLang=en
- group: commercial
  title: ''
  type: Pricing
  url: https://snappykraken.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://snappykraken.com/news
- group: company
  title: ''
  type: Blog
  url: https://snappykraken.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.snappykraken.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snappykraken
- group: auth
  href: https://artifacts.apis.io/snappy-kraken/security/snappy-kraken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snappy-kraken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snappykraken.com/
created: '2026-12-22'
description: Snappy Kraken provides a comprehensive marketing platform tailored for financial advisors, marketing teams, and enterprise firms. It integrates website content, CRM systems, and follow‑up workflows into a single solution, enabling users to streamline client acquisition, nurture relationships, and automate marketing processes across multiple channels. The platform emphasizes compliance, data security, and customizable outreach to meet the regulatory demands of the financial services industry.
image: https://snappykraken.com/hubfs/Group%2015361.webp
layout: provider
modified: '2026-12-22'
name: Snappy Kraken
nav: Providers
network: true
overview: 'Snappy Kraken is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Financial Services, CRM, and Automation.


  Snappy Kraken''s developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Snappy Kraken Plans Pricing
  plan_count: 13
  slug: snappy-kraken-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snappy Kraken Domain Security
  slug: snappy-kraken-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snappy-kraken
tags:
- Company
- Marketing
- Financial Services
- CRM
- Automation
website: https://snappykraken.com/
---
