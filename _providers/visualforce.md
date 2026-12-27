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
api_count: 1
apis:
- description: Visualforce is the Salesforce framework for building custom user interfaces using tag-based markup and Apex server-side controllers. Developers use it to create pages, email templates, and PDF documen
  name: Visualforce
  slug: visualforce-api
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/visualforce/plans/visualforce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/visualforce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/visualforce/rate-limits/visualforce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visualforce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/visualforce/finops/visualforce-finops.yml
  title: ''
  type: FinOps
  url: finops/visualforce-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: auth
  href: https://artifacts.apis.io/visualforce/security/visualforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visualforce-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/atlas.en-us.pages.meta/pages/
- group: start
  title: ''
  type: GettingStarted
  url: https://trailhead.salesforce.com/en/content/learn/modules/visualforce_fundamentals
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://developer.salesforce.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/visualforce
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: learn
  title: ''
  type: Training
  url: https://trailhead.salesforce.com/en/content/learn/modules/visualforce_fundamentals
- group: other
  href: https://artifacts.apis.io/visualforce/privacy/visualforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/visualforce-privacy-policy.yml
created: '2024-01-01'
description: Visualforce is a framework that enables developers to build sophisticated, custom user interfaces that can be hosted natively on the Salesforce platform. It uses a tag-based markup language similar to HTML and provides a component-based development model for building pages, email templates, and PDF documents within Salesforce.
features:
- description: HTML-like tag-based markup for building custom Salesforce pages without JavaScript frameworks.
  name: Tag-Based Markup Language
- description: Reusable Visualforce components for consistent UI patterns across Salesforce applications.
  name: Component-Based Architecture
- description: Server-side Apex controllers for business logic, data access, and page flow control.
  name: Apex Controller Integration
- description: Built-in controllers for CRUD operations on standard and custom Salesforce objects.
  name: Standard Controllers
- description: Render Visualforce pages as PDF documents for invoices, reports, and printable content.
  name: PDF Generation
- description: Build dynamic HTML email templates with merge fields and conditional content.
  name: Email Templates
finops:
- has_sources: false
  method: generated
  name: Visualforce Finops
  primary_unit: request
  service_category: API
  slug: visualforce-finops
  template: true
image: /assets/icons/visualforce.png
integrations:
- description: Visualforce pages can be embedded in Lightning Experience as components and tabs.
  name: Salesforce Lightning
- description: Server-side controller integration with Apex for database access and business logic.
  name: Apex
- description: Asynchronous JavaScript calls to Apex methods for dynamic page interactions.
  name: JavaScript Remoting
- description: Client-side integration with Salesforce REST APIs for CRUD operations.
  name: Salesforce REST API
- description: Embed external applications within Visualforce pages using Canvas framework.
  name: Force.com Canvas
layout: provider
modified: '2026-04-18'
name: Visualforce
nav: Providers
network: true
overview: 'Visualforce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Salesforce, UI Framework, and Web Development.


  Visualforce''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, Stack Overflow tag, training material, and 9 more developer resources.'
plans:
- name: Visualforce Plans Pricing
  plan_count: 3
  slug: visualforce-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Visualforce Rate Limits
  slug: visualforce-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/visualforce/visualforce-2026-06-20T201104.png
security:
- kind: domain-security
  name: Visualforce Domain Security
  slug: visualforce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: visualforce
tags:
- Salesforce
- UI Framework
- Web Development
use_cases:
- description: Build custom UI pages that extend Salesforce functionality beyond standard page layouts.
  name: Custom Salesforce Pages
- description: Generate branded PDFs for invoices, quotes, contracts, and reports from Salesforce data.
  name: PDF Document Generation
- description: Create rich HTML email templates with dynamic content from Salesforce records.
  name: Custom Email Templates
- description: Build custom analytics dashboards and data visualization pages within Salesforce.
  name: Embedded Dashboards
- description: Create multi-step form workflows for complex data entry processes.
  name: Wizard-Style Forms
website: https://www.salesforce.com/
---
