---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/powerrouter/plans/powerrouter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powerrouter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/powerrouter/changelog/powerrouter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/powerrouter-changelog.yml
- group: other
  href: https://artifacts.apis.io/powerrouter/hosts/powerrouter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powerrouter-hosts.yml
- group: build
  href: https://artifacts.apis.io/powerrouter/integrations/powerrouter-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/powerrouter-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/powerrouter/vendors/powerrouter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powerrouter-vendors.yml
- group: auth
  href: https://artifacts.apis.io/powerrouter/security/powerrouter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powerrouter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.powerrouter.io
- group: commercial
  title: ''
  type: Pricing
  url: https://powerrouter.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powerrouter.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powerrouter.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://powerrouter.io/support_articles/
- group: company
  title: ''
  type: Blog
  url: https://powerrouter.io/resources/blogs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://powerrouter.io/support_articles/category/release_notes/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://powerrouter.io/privacy/
coverage:
  checked: '2026-12-23'
  detail: PowerRouter ships only as a Salesforce AppExchange managed package configured inside the customer org; its help center (powerrouter.io/support_articles) documents admin setup and release notes, and no API reference, spec, SDK, MCP server or developer docs exist on powerrouter.io (api.powerrouter.io does not resolve).
  evidence:
  - status: 200
    url: https://powerrouter.io/support_articles/
  - status: 200
    url: https://powerrouter.io/support_articles/installing-powerrouter/
  - status: 404
    url: https://powerrouter.io/openapi.json
  - status: 404
    url: https://powerrouter.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: PowerRouter is a Salesforce-native, no-code lead routing and GTM workflow automation product from Ziguar Tech (Ziguar, Inc.; Y Combinator backed). Installed as a managed package from Salesforce AppExchange, it routes Leads, Contacts, Accounts, Opportunities, Cases and custom objects with round robin, weighted and load-balanced assignment, lead-to-account matching, SLA reassignment, deduplication and merge, territory and capacity management, with Slack notifications. PowerRouter does not publish a public API, SDK or developer program; its surface lives inside the customer's Salesforce org.
image: https://powerrouter.io/wp-content/uploads/2023/07/PowerRouter.webp
layout: provider
modified: '2026-12-23'
name: PowerRouter
nav: Providers
network: true
overview: 'PowerRouter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Routing, Salesforce, Sales Operations, and Revenue Operations.


  PowerRouter''s developer surface includes changelog, pricing, support, engineering blog, and 10 more developer resources.'
plans:
- name: PowerRouter Plans Pricing
  plan_count: 6
  slug: powerrouter-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PowerRouter Domain Security
  slug: powerrouter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powerrouter
tags:
- Company
- Lead Routing
- Salesforce
- Sales Operations
- Revenue Operations
- CRM
- Workflow Automation
website: https://www.powerrouter.io
---
