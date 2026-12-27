---
access_model:
  confidence: high
  label: Freemium · Self-serve signup · 14-day trial
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - https://www.simpleanalytics.com/pricing
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Simple Analytics Agentic Access
  operation_count: 5
  slug: simpleanalytics-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://simpleanalytics.com
  baseurl_source: declared
  description: The Events API from Simple Analytics — server-side collection of custom events and page views, with customer-defined metadata, posted unauthenticated to the collection queue.
  name: Simple Analytics Events API
  phrasing_intents:
  - id: collectEvent
    intent: Send a server-side event or pageview
    question: How do I send a pageview from my server instead of the browser?
  phrasing_ops: 1
  slug: simpleanalytics-events-api
- baseURL: https://simpleanalytics.com
  baseurl_source: declared
  description: The Export API from Simple Analytics — raw, unsampled data point export (page views and events) as JSON or CSV over a date range, with per-field selection.
  name: Simple Analytics Export API
  phrasing_intents:
  - id: exportDataPoints
    intent: Export raw pageviews or events as CSV or JSON
    question: How do I download every pageview or event for a hostname as CSV?
  phrasing_ops: 1
  slug: simpleanalytics-export-api
- baseURL: https://simpleanalytics.com
  baseurl_source: declared
  description: The Stats API from Simple Analytics — the aggregated dashboard statistics (pageviews, visitors, histogram, pages, countries, referrers, UTM and device breakdowns) as JSON for any tracked hostname.
  name: Simple Analytics Stats API
  phrasing_intents:
  - id: getStats
    intent: Get dashboard stats for a website
    question: How many pageviews did my site get last month?
  phrasing_ops: 1
  slug: simpleanalytics-stats-api
- baseURL: https://simpleanalytics.com
  baseurl_source: declared
  description: The Websites API from Simple Analytics — the Admin surface for listing the websites in an account and adding a new one with timezone, visibility and label.
  name: Simple Analytics Websites API
  phrasing_intents:
  - id: listWebsites
    intent: List websites in the dashboard
    question: Which websites are in my Simple Analytics dashboard?
  - id: addWebsite
    intent: Add a new website to the dashboard
    question: How do I add a new website to my dashboard?
  phrasing_ops: 2
  slug: simpleanalytics-websites-api
artifact_total: 22
collections:
- collection_type: open
  name: Simple Analytics Events API
  slug: open-simpleanalytics-events-api
- collection_type: open
  name: Simple Analytics Events Export API
  slug: open-simpleanalytics-export-api
- collection_type: open
  name: Simple Analytics Events Stats API
  slug: open-simpleanalytics-stats-api
- collection_type: open
  name: Simple Analytics Events Websites API
  slug: open-simpleanalytics-websites-api
- collection_type: open
  name: Simple Analytics API
  slug: open-simpleanalytics
common:
- group: other
  href: https://artifacts.apis.io/simpleanalytics/capabilities/simpleanalytics-capability-edges.yml
  title: Simple Analytics Business Capability Map
  type: CapabilityMap
  url: capabilities/simpleanalytics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/simpleanalytics/agentic-access/simpleanalytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpleanalytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simpleanalytics/security/simpleanalytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpleanalytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simpleanalytics/authentication/simpleanalytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpleanalytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/simpleanalytics/conventions/simpleanalytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simpleanalytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/simpleanalytics/errors/simpleanalytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpleanalytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpleanalytics/data-model/simpleanalytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simpleanalytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/simpleanalytics/lifecycle/simpleanalytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simpleanalytics-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simpleanalytics.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.simpleanalytics.com/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.simpleanalytics.com/roadmap
- group: design
  href: https://artifacts.apis.io/simpleanalytics/conformance/simpleanalytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpleanalytics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.simpleanalytics.com/gdpr-compliance
- group: auth
  href: https://artifacts.apis.io/simpleanalytics/security/simpleanalytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simpleanalytics-trust-center.yml
- group: build
  href: https://artifacts.apis.io/simpleanalytics/packages/simpleanalytics-packages.yml
  title: ''
  type: Packages
  url: packages/simpleanalytics-packages.yml
- group: build
  href: https://artifacts.apis.io/simpleanalytics/packages/simpleanalytics-packages.yml
  title: ''
  type: SDKs
  url: packages/simpleanalytics-packages.yml
- group: design
  href: https://artifacts.apis.io/simpleanalytics/components/simpleanalytics-components.yml
  title: ''
  type: Components
  url: components/simpleanalytics-components.yml
- group: start
  href: https://artifacts.apis.io/simpleanalytics/sandbox/simpleanalytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/simpleanalytics-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/simpleanalytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/simpleanalytics/mcp/simpleanalytics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simpleanalytics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simpleanalytics/llms/simpleanalytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpleanalytics-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://simpleanalytics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simpleanalytics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simpleanalytics
- group: company
  title: ''
  type: Website
  url: https://www.simpleanalytics.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.simpleanalytics.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simpleanalytics.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.simpleanalytics.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.simpleanalytics.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.simpleanalytics.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simpleanalytics.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.simpleanalytics.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.simpleanalytics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simpleanalytics.com/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simpleanalytics.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/simpleanalytics/plans/simpleanalytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpleanalytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simpleanalytics/rate-limits/simpleanalytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simpleanalytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simpleanalytics/finops/simpleanalytics-finops.yml
  title: ''
  type: FinOps
  url: finops/simpleanalytics-finops.yml
- group: commercial
  href: https://artifacts.apis.io/simpleanalytics/terms/simpleanalytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpleanalytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpleanalytics/privacy/simpleanalytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpleanalytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpleanalytics/compliance/simpleanalytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simpleanalytics-compliance.yml
- group: other
  href: https://artifacts.apis.io/simpleanalytics/eligibility/simpleanalytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpleanalytics-eligibility.yml
created: '2026-06-21'
description: Simple Analytics is a privacy-first, cookieless web analytics platform built and hosted in the European Union by Simple Analytics B.V. in the Netherlands. It collects no personal data, sets no cookies, stores no IP addresses and needs no consent banner, while exposing a REST API surface to pull aggregated dashboard statistics, export raw unsampled data points (page views and events) to warehouses and BI tools, collect custom events server-side from backends and mobile apps, and administer the websites in an account. Public websites can be read anonymously on both read APIs, and a large first-party plugin library installs the tracking script across common frameworks and CMSes.
finops:
- has_sources: true
  method: derived
  name: Simple Analytics Finops
  primary_unit: 100k pageviews (slider 100k–2.5m)
  service_category: ''
  slug: simpleanalytics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simpleanalytics.png
layout: provider
modified: '2026-08-13'
name: Simple Analytics
nav: Providers
network: true
overview: 'Simple Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Export API, Stats API, and 1 more. Tagged areas include Analytics, Web Analytics, Privacy, Cookieless, and GDPR.


  The Simple Analytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Simple Analytics'' developer surface includes authentication, changelog, sandbox, engineering blog, documentation, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Simple Analytics Plans Pricing
  plan_count: 3
  slug: simpleanalytics-plans-pricing
- name: Simple Analytics Price Estimates
  plan_count: 0
  slug: simpleanalytics-price-estimates
random_paper: 18
rate_limits:
- limit_count: 0
  name: Simple Analytics Rate Limits
  slug: simpleanalytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Simple Analytics API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: simpleanalytics-rules
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.81
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simpleanalytics/simpleanalytics-2026-08-17T080419.png
security:
- kind: authentication
  name: Simple Analytics Authentication
  slug: simpleanalytics-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Simple Analytics Domain Security
  slug: simpleanalytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Simple Analytics Trust Center
  slug: simpleanalytics-trust-center
  summary_line: ISO 27001, HIPAA, PCI DSS
skill_count: 4
skills:
- name: simpleanalytics-collect-server-side-events
  slug: simpleanalytics-collect-server-side-events
  url: https://artifacts.apis.io/simpleanalytics/skills/simpleanalytics-collect-server-side-events.md
- name: simpleanalytics-export-raw-data-points
  slug: simpleanalytics-export-raw-data-points
  url: https://artifacts.apis.io/simpleanalytics/skills/simpleanalytics-export-raw-data-points.md
- name: simpleanalytics-manage-websites
  slug: simpleanalytics-manage-websites
  url: https://artifacts.apis.io/simpleanalytics/skills/simpleanalytics-manage-websites.md
- name: simpleanalytics-pull-website-stats
  slug: simpleanalytics-pull-website-stats
  url: https://artifacts.apis.io/simpleanalytics/skills/simpleanalytics-pull-website-stats.md
slug: simpleanalytics
tags:
- Analytics
- Web Analytics
- Privacy
- Cookieless
- GDPR
- Event
- Data Export
- Europe
website: https://www.simpleanalytics.com
---
