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
- group: docs
  title: ''
  type: Documentation
  url: https://help.soon.app/
- group: commercial
  href: https://artifacts.apis.io/soon/plans/soon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soon-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/soon/hosts/soon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soon-hosts.yml
- group: build
  href: https://artifacts.apis.io/soon/integrations/soon-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/soon-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/soon/vendors/soon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soon/security/soon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soon.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soon.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.soon.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soon.app/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soon.app/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://my.soon.app/register
- group: start
  title: ''
  type: Login
  url: https://my.soon.app/login
- group: operate
  title: ''
  type: Support
  url: https://www.soon.app/contact
coverage:
  checked: '2026-12-23'
  detail: Soon's site (www.soon.app) is a Webflow marketing site for a consumer crypto auto-investing subscription app with no developer, API or docs pages (/developers and /api return 404, no llms.txt), the linked help center host help.soon.app does not resolve, and the only API hosts are undocumented app backends (api.soon.app /graphql and /mcp answer 401 to anonymous and control requests alike).
  evidence:
  - status: 200
    url: https://www.soon.app/
  - status: 404
    url: https://www.soon.app/developers
  - status: 404
    url: https://www.soon.app/api
  - status: 404
    url: https://www.soon.app/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Soon (Safehaven Labs Inc., DBA Soon) is a Y Combinator-backed consumer app for fully automated crypto investing. It connects to a user's existing trading platforms and exchanges and automates buying, selling, stop-loss, reinvesting, tax-loss harvesting and capital-gains tax tracking (Tax Stash), sold as monthly or annual subscription tiers. Soon publishes no public developer API, documentation or SDK.
layout: provider
modified: '2026-12-23'
name: Soon
nav: Providers
network: true
overview: 'Soon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crypto Investing, Automation, Trading Tools, and Team Plans.


  Soon''s developer surface includes documentation, pricing, engineering blog, signup flow, support, and 9 more developer resources.'
plans:
- name: Soon Plans Pricing
  plan_count: 3
  slug: soon-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soon Domain Security
  slug: soon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soon
tags:
- Crypto Investing
- Automation
- Trading Tools
- Team Plans
website: https://www.soon.app/
---
