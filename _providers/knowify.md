---
access_model:
  confidence: low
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
  href: https://artifacts.apis.io/knowify/security/knowify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.knowify.com
- group: other
  title: ''
  type: Product
  url: https://knowify.com/construction-project-management-software/
- group: commercial
  title: ''
  type: Pricing
  url: https://knowify.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://knowify.com/integrations/
- group: other
  title: ''
  type: QuickBooks
  url: https://knowify.com/quickbooks/
- group: other
  title: ''
  type: ServiceWork
  url: https://knowify.com/service-work/
- group: other
  title: ''
  type: CaseStudies
  url: https://knowify.com/case-studies/
- group: other
  title: ''
  type: Resources
  url: https://knowify.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://knowify.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://knowify.zendesk.com/hc/en-us
- group: start
  title: ''
  type: RequestDemo
  url: https://knowify.com/request-demo/
- group: company
  title: ''
  type: About
  url: https://knowify.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://knowify.com/contact/
- group: other
  title: ''
  type: AppMarketplace
  url: https://quickbooks.intuit.com/app/apps/appdetails/knowify/en-us/
- group: build
  title: ''
  type: ZapierIntegration
  url: https://zapier.com/apps/knowify/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/knowify
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/knowifyapp
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/knowifyapp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@knowifyapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/knowifyapp/
created: '2026-05-25'
description: Knowify is a New York-based construction management SaaS for trade contractors (electrical, plumbing, HVAC, painting, remodeling, concrete, excavation), covering the full job lifecycle from bidding through payment on a single platform. The product spans project execution (estimating, proposals and contracts, change orders, RFIs and submittals, scheduling, daily logs, document and photo management), service work (dispatch, invoicing, payments, field operations, asset and inventory management), and financial management (AIA billing, job costing, prevailing wage, purchase orders, expenses, WIP and reporting). Knowify is positioned as the official construction software partner of QuickBooks Online and offers deep two-way sync with QuickBooks Online, QuickBooks Desktop, Intuit Enterprise Suite, QuickBooks Payroll, QuickBooks Payments, and QuickBooks Time, alongside native integrations with CompanyCam, Billd, Lumber, eBacon, and AIA Contract Documents. Third-party automation is available
  via Zapier. Pricing starts at $99/month (Core), $249/month (Advanced), and custom Enterprise, with paid add-ons for Service Pro, Live Equipment Tracking (FleetSharp), AI Dashcams, and Tool Tracking. Knowify does not publish a public REST API, webhooks specification, SDK, CLI, or developer portal; programmatic access for third parties is limited to Zapier and the QuickBooks ecosystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/knowify.png
layout: provider
modified: '2026-05-25'
name: Knowify
nav: Providers
network: true
overview: 'Knowify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Construction Management, Job Costing, Project Management, and Trade Contractors.


  Knowify''s developer surface includes pricing, engineering blog, support, YouTube channel, and 17 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowify/knowify-2026-06-20T184117.png
security:
- kind: domain-security
  name: Knowify Domain Security
  slug: knowify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: knowify
tags:
- Construction
- Construction Management
- Job Costing
- Project Management
- Trade Contractors
- Field Service Management
- Service Dispatch
- Estimating
- AIA Billing
- Invoicing
- Time Tracking
- QuickBooks
- QuickBooks Online
- Intuit Enterprise Suite
- Zapier
- Construction SaaS
- Vertical SaaS
website: https://www.knowify.com
---
