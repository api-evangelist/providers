---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/silkchart/plans/silkchart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silkchart-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/silkchart/hosts/silkchart-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/silkchart-hosts.yml
- group: build
  href: https://artifacts.apis.io/silkchart/integrations/silkchart-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/silkchart-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/silkchart/vendors/silkchart-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/silkchart-vendors.yml
- group: auth
  href: https://artifacts.apis.io/silkchart/security/silkchart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silkchart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silkchart.com
- group: company
  title: ''
  type: Blog
  url: https://www.silkchart.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.silkchart.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.silkchart.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.silkchart.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silkchart.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.silkchart.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silkchart/
- group: other
  title: ''
  type: X
  url: https://x.com/SilkChart
coverage:
  checked: '2026-12-23'
  detail: SilkChart is a hosted sales-call coaching app whose Webflow site links only to app.silkchart.com login/register, names integrations (Zoom, Meet, Teams, Slack, CRM) only in its pricing table, and serves 404 at /docs, /api and /integrations with no OpenAPI, GraphQL, MCP or llms.txt on www, app or api.silkchart.com.
  evidence:
  - status: 200
    url: https://www.silkchart.com
  - status: 200
    url: https://www.silkchart.com/pricing
  - status: 404
    url: https://www.silkchart.com/docs
  - status: 404
    url: https://www.silkchart.com/api
  - status: 404
    url: https://www.silkchart.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SilkChart is a San Francisco-based, Y Combinator-backed sales call analysis platform (operated by SandyLane Tech, Inc.) for B2B SaaS sales teams. It records and transcribes sales calls, measures how well reps execute sales playbooks such as MEDDIC, Challenger, SPIN and SPICED, and delivers AI coaching feedback, deal-health signals and alerts to email, Slack and CRM. It publishes no public developer API.
image: https://cdn.prod.website-files.com/67293b586776a82aedd75083/6734ff97de42b807d4dc0872_Open%20Graph%20Image.png
layout: provider
modified: '2026-12-23'
name: SilkChart
nav: Providers
network: true
overview: 'SilkChart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Call Analytics, AI Coaching, B2B SaaS, Sales, and Conversation Intelligence.


  SilkChart''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
plans:
- name: SilkChart Plans Pricing
  plan_count: 3
  slug: silkchart-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SilkChart Domain Security
  slug: silkchart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silkchart
tags:
- Call Analytics
- AI Coaching
- B2B SaaS
- Sales
- Conversation Intelligence
- Call Recording
website: https://www.silkchart.com
---
