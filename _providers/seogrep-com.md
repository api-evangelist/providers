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
api_count: 1
apis:
- description: SeoGrep provides an API accessed via a personal MCP URL for SEO analysis. Documentation is at https://seogrep.com/docs but no machine‑readable contract was found.
  name: SeoGrep API
  slug: seogrep-api
artifact_total: 3
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://seogrep.com/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/seogrep-com/plans/seogrep-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seogrep-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/seogrep-com/hosts/seogrep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seogrep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seogrep-com/vendors/seogrep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seogrep-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seogrep-com/security/seogrep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seogrep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seogrep.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seogrep.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://seogrep.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://seogrep.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seogrep.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seogrep.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://seogrep.com/signup
- group: start
  title: ''
  type: Login
  url: https://seogrep.com/login
coverage:
  checked: '2026-11-24'
  detail: Documentation is public but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://seogrep.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SeoGrep provides AI‑powered SEO analysis directly within chat assistants. Users can add a URL to Claude, Cursor, Windsurf or other AI tools and receive detailed crawls, audits, keyword research, and technical SEO recommendations in natural language. The service offers a free trial with 200 credits, no credit‑card required, and integrates with Google Search Console for deeper insights. It emphasizes privacy, stating that site data is never used to train AI models.
image: https://seogrep.com/og.png
layout: provider
modified: '2026-11-24'
name: SeoGrep
nav: Providers
network: true
overview: 'SeoGrep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Analytics, Marketing, and Software-as-a-Service.


  SeoGrep''s developer surface includes getting-started guide, documentation, pricing, engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: SeoGrep Plans Pricing
  plan_count: 4
  slug: seogrep-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SeoGrep Domain Security
  slug: seogrep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seogrep-com
tags:
- SEO
- Artificial Intelligence
- Analytics
- Marketing
- Software-as-a-Service
website: https://seogrep.com/
---
