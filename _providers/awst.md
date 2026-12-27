---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/awst/security/awst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workramen.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workramen.com/newpricing
- group: company
  title: ''
  type: Blog
  url: https://www.workramen.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workramen.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.workramen.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.workramen.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.workramen.com/auth/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workramen/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/_WorkRamen_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCK4MncKi1QQGGRs1TZF00KA
- group: commercial
  href: https://artifacts.apis.io/awst/terms/awst-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awst-terms-of-service.yml
created: '2026-07-17'
description: AWST is the software company behind WorkRamen, a productivity and business-operations platform aimed at small and medium businesses, startups, agencies, and freelancers. WorkRamen brings meeting scheduling (with Google Calendar and Outlook sync, plus Google Meet and Zoom), trackable document sharing, secure e-signatures, routing forms, visitor management, and Stripe-based payment acceptance into a single workspace. AWST is a 500 Global portfolio company. As of this enrichment pass the company operates a SaaS product only — its brand domain awst.io redirects to workramen.com, and no public developer API, OpenAPI specification, developer portal, or API documentation surface could be found.
image: https://cdn.prod.website-files.com/656eaeba0be1d5284a76dd49/6644b61def38e39ae5800976_UI%20Images.png
layout: provider
modified: '2026-07-18'
name: AWST
nav: Providers
network: true
overview: 'AWST is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Scheduling, Document Management, and E-Signature.


  AWST''s developer surface includes pricing, engineering blog, support, signup flow, YouTube channel, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/awst/awst-2026-07-25T202029.png
security:
- kind: domain-security
  name: AWST Domain Security
  slug: awst-domain-security
  summary_line: TLSv1.3 · DMARC
slug: awst
tags:
- Company
- Productivity
- Scheduling
- Document Management
- E-Signature
- Software-as-a-Service
- Workflows
- Calendar
- Small Business
website: https://www.workramen.com
---
