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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/confluence-unity/plans/confluence-unity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confluence-unity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/confluence-unity/rate-limits/confluence-unity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/confluence-unity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/confluence-unity/finops/confluence-unity-finops.yml
  title: ''
  type: FinOps
  url: finops/confluence-unity-finops.yml
- group: auth
  href: https://artifacts.apis.io/confluence-unity/security/confluence-unity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/confluence-unity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/confluence-unity/security/confluence-unity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confluence-unity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.confluence.com/
- group: other
  title: ''
  type: Products
  url: https://www.confluence.com/products/
- group: other
  title: ''
  type: AI Innovation
  url: https://www.confluence.com/ai-innovation-lab-unveils-unity-rex/
- group: company
  title: ''
  type: Blog
  url: https://www.confluence.com/insights/
- group: operate
  title: ''
  type: Contact
  url: https://www.confluence.com/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.confluence.com/careers/
- group: start
  title: ''
  type: Login
  url: https://www.confluence.com/login/
created: '2024-01-01'
description: Confluence Unity is the unified fund administration and reporting platform from Confluence Technologies, a software provider focused on the global investment management industry. The Unity suite (including Unity Financial Reporting, Unity Performance, and Unity Rex for AI-driven reconciliation) consolidates data, regulatory and shareholder reporting, and performance analytics for asset managers, fund administrators, and asset servicers. Confluence operates Unity as a hosted SaaS platform with integrations into client data warehouses; the public site does not publish open developer API documentation, so developer access is typically arranged through Confluence account teams.
finops:
- has_sources: false
  method: generated
  name: Confluence Unity Finops
  primary_unit: request
  service_category: API
  slug: confluence-unity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/confluence-unity.png
layout: provider
modified: '2026-07-25'
name: Confluence Unity
nav: Providers
network: true
overview: 'Confluence Unity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Asset Servicing, Financial Reporting, Fund Administration, and Investment Management.


  Confluence Unity''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Confluence Unity Plans Pricing
  plan_count: 3
  slug: confluence-unity-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Confluence Unity Rate Limits
  slug: confluence-unity-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 10.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 16.7
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/confluence-unity/confluence-unity-2026-06-20T174856.png
security:
- kind: domain-security
  name: Confluence Unity Domain Security
  slug: confluence-unity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Confluence Unity Vulnerability Disclosure
  slug: confluence-unity-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: confluence-unity
tags:
- Asset Management
- Asset Servicing
- Financial Reporting
- Fund Administration
- Investment Management
- Performance Analytics
- Regulatory Reporting
- Software-as-a-Service
website: https://www.confluence.com/
---
