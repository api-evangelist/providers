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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Share Creators integrations page says customers can "use our open API to connect all of your tools" and directs them to contact the company; no public API reference, base URL or machine-readable c
  name: Share Creators Open API
  slug: share-creators-open-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/share-creators/plans/share-creators-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/share-creators-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/share-creators/integrations/share-creators-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/share-creators-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/share-creators/hosts/share-creators-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/share-creators-hosts.yml
- group: other
  href: https://artifacts.apis.io/share-creators/vendors/share-creators-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/share-creators-vendors.yml
- group: auth
  href: https://artifacts.apis.io/share-creators/security/share-creators-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/share-creators-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharecreators.com
- group: company
  title: ''
  type: Blog
  url: https://www.sharecreators.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sharecreators.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.sharecreators.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.sharecreators.com/integration
- group: company
  title: ''
  type: About
  url: https://www.sharecreators.com/about
- group: start
  title: ''
  type: SignUp
  url: https://product.blueberry-ai.com/start?redirect=%2Forange
- group: commercial
  title: ''
  type: TermsOfService
  url: https://product.blueberry-ai.com/static/html/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://product.blueberry-ai.com/static/html/policy.html
coverage:
  checked: '2026-12-24'
  detail: The sharecreators.com integrations page advertises an "open API" but offers only a "Contact us" link, and no API reference, OpenAPI/GraphQL contract or developer portal is published on sharecreators.com or product.blueberry-ai.com (whose /openapi.json and /swagger.json return the app's HTML shell).
  evidence:
  - status: 200
    url: https://www.sharecreators.com/integration
  - status: 200
    url: https://product.blueberry-ai.com/openapi.json
  reason: sales-gate
  state: gated
created: '2026-12-21'
description: Share Creators is a software company based in Burlingame, in the San Francisco Bay Area, that builds an AI-powered digital asset management (DAM) platform, marketed with the Blueberry product (product.blueberry-ai.com). It manages visual and 3D assets of all file types (including 3ds Max and Maya files) with AI recognition and search, workflow integrations and team collaboration for gaming, advertising design, e-commerce, industrial and architectural design teams, and also offers game art consulting services.
image: https://static1.squarespace.com/static/664c51e4e83baf41b1dbc393/t/664c52b3e83baf41b1dbe670/1631830492068/PPT4-100.jpg?format=1500w
layout: provider
modified: '2026-12-24'
name: Share Creators
nav: Providers
network: true
overview: 'Share Creators is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Asset Management, Artificial Intelligence, Gaming, and Design.


  Share Creators'' developer surface includes engineering blog, pricing, support, signup flow, and 10 more developer resources.'
plans:
- name: Share Creators Plans Pricing
  plan_count: 5
  slug: share-creators-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Share Creators Rate Limits
  slug: share-creators-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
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
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Share Creators Domain Security
  slug: share-creators-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: share-creators
tags:
- Company
- Digital Asset Management
- Artificial Intelligence
- Gaming
- Design
- Collaboration
- 3D
website: https://sharecreators.com
---
