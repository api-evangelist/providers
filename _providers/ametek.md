---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'AMETEK provides advanced electronic instruments and electromechanical devices for energy, aerospace, power, research, medical, and industrial markets. The corporate site is not a developer surface: th'
  name: AMETEK Website
  provenance: unpublished
  slug: website
- description: The public API reference for Crank Storyboard, the embedded graphical-interface development platform AMETEK acquired with Crank Software. Nine documented API families across 313 server-rendered, versi
  name: Crank Storyboard APIs
  slug: crank-storyboard
- baseURL_template: http://{device_host}:{port}/api/v1
  baseurl_source: spec_template
  description: Read the currently active alarm set reported by the UPS.
  name: AMETEK Alarms API
  slug: ametek-alarms-api
- baseURL_template: http://{device_host}:{port}/api/v1
  baseurl_source: spec_template
  description: Identify the adapter itself — model, serial, firmware, network interfaces and httpd state.
  name: AMETEK Device Identity API
  slug: ametek-device-identity-api
- baseURL_template: http://{device_host}:{port}/api/v1
  baseurl_source: spec_template
  description: Read the live electrical, battery and load state of the attached UPS.
  name: AMETEK UPS Monitoring API
  slug: ametek-ups-monitoring-api
artifact_total: 28
common:
- group: commercial
  href: https://artifacts.apis.io/ametek/finops/ametek-finops.yml
  title: ''
  type: FinOps
  url: finops/ametek-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.ametek.com/
- group: auth
  href: https://artifacts.apis.io/ametek/authentication/ametek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ametek-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ametek/security/ametek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ametek-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/ametek/openapi/_original/ametek-powervar-isite-pro-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ametek-powervar-isite-pro-openapi.yml
- group: other
  href: https://artifacts.apis.io/ametek/overlays/ametek-powervar-isite-pro-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ametek-powervar-isite-pro-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ametek/authentication/ametek-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ametek-authentication.yml
- group: design
  href: https://artifacts.apis.io/ametek/conventions/ametek-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ametek-conventions.yml
- group: design
  href: https://artifacts.apis.io/ametek/errors/ametek-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ametek-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ametek/lifecycle/ametek-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ametek-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ametek/lifecycle/ametek-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ametek-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ametek/conformance/ametek-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ametek-conformance.yml
- group: design
  href: https://artifacts.apis.io/ametek/data-model/ametek-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ametek-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ametek/mcp/ametek-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ametek-mcp.yml
- group: build
  href: https://artifacts.apis.io/ametek/mcp/ametek-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ametek-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ametek/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ametek/llms/ametek-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ametek-llms.txt
- group: build
  href: https://artifacts.apis.io/ametek/packages/ametek-packages.yml
  title: ''
  type: Packages
  url: packages/ametek-packages.yml
- group: build
  href: https://artifacts.apis.io/ametek/packages/ametek-packages.yml
  title: ''
  type: SDKs
  url: packages/ametek-packages.yml
- group: operate
  href: https://artifacts.apis.io/ametek/changelog/ametek-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ametek-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/ametek/plans/ametek-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ametek-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ametek/rate-limits/ametek-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ametek-rate-limits.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crank-software
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cranksoftware.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cranksoftware.com/docs/9.0/category/storyboard-apis
- group: company
  title: ''
  type: Blog
  url: https://www.ametek.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.ametek.com/careers
- group: start
  title: ''
  type: Portal
  url: https://www.ametek.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ametek.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ametek.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.ametek.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ametek
- group: other
  title: ''
  type: X
  url: https://twitter.com/AMETEKInc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/ametek
created: '2024-01-01'
description: 'AMETEK is a leading global manufacturer of electronic instruments and electromechanical devices with annual sales of over $6 billion. The company operates through two differentiated business segments: Electronic Instruments Group (EIG) and Electromechanical Group (EMG), serving industries including energy, aerospace, power, medical, research, and industrial markets with advanced analytical, test and measurement instrumentation, and precision motion control solutions.'
features:
- description: Advanced analytical, test and measurement instrumentation for energy, aerospace, power, research, medical, and industrial markets worldwide.
  name: Electronic Instruments Group
- description: Automation and precision motion control solutions, highly engineered electrical interconnects, specialty metals, and thermal management systems.
  name: Electromechanical Group
- description: Complex energy management solutions for data center operators including real-time simulation technology for power systems risk management.
  name: Data Center Power Management
- description: High-performance motors, drives, and motion control systems for aerospace, defense, medical, and industrial automation applications.
  name: Precision Motion Control
- description: Specialty metals, engineered materials, and thermal management components for demanding applications in aerospace, defense, and industrial markets.
  name: Advanced Materials
- description: Precision instruments for measuring electrical, physical, and chemical properties in laboratory, industrial, and field environments.
  name: Test and Measurement Instruments
- description: Real-time process monitoring and control instrumentation for energy production, chemical processing, and manufacturing industries.
  name: Process Monitoring and Control
finops:
- has_sources: true
  method: generated
  name: AMETEK Finops
  primary_unit: ''
  service_category: Electronic Instruments
  slug: ametek-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ametek.png
integrations:
- description: Integrated supplier to major aerospace and defense OEMs providing precision components and subsystems for aircraft and defense systems.
  name: Aerospace and Defense Supply Chain
- description: Solutions integrated with oil and gas, power generation, and utilities for real-time process monitoring and control.
  name: Energy Industry Partners
jsonld:
- class_count: 18
  name: Ametek Context
  property_count: 21
  slug: ametek-context
layout: provider
modified: '2026-09-16'
name: AMETEK
nav: Providers
network: true
overview: 'AMETEK publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Alarms API, Device Identity API, and UPS Monitoring API. Tagged areas include Electronic Instruments, Test and Measurement, Aerospace, Energy, and Industrial.


  The AMETEK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AMETEK''s developer surface includes authentication, changelog, documentation, API reference, engineering blog, developer portal, support, and 27 more developer resources.'
plans:
- name: AMETEK Plans Pricing
  plan_count: 0
  slug: ametek-plans-pricing
press:
- date: ''
  title: AMETEK Announces Record First Quarter 2026 Results ...
  url: https://www.prnewswire.com/news-releases/ametek-announces-record-first-quarter-2026-results-and-raises-full-year-guidance-302757938.html
- date: ''
  title: Looking Toward the Future of Deep Learning
  url: https://www.ametekaegis.com/resources/blog/2019/december/looking-toward-the-future-of-deep-learning
- date: ''
  title: News
  url: https://virtekvision.com/blogs/news
- date: ''
  title: AMETEK Expands Ultra Precision Technologies Division ...
  url: https://metrology.news/ametek-expands-ultra-precision-technologies-division-with-completion-of-faro-acquisition-completion/
- date: ''
  title: Enabling Artificial Intelligence through advanced ...
  url: https://www.ametek.com/our-stories/stories/innovation/2023/august/ametek-enabling-ai
random_paper: 31
rate_limits:
- limit_count: 0
  name: AMETEK Rate Limits
  slug: ametek-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: AMETEK API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: ametek-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 30
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 23.1
    developer_ergonomics: 52.9
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 33.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ametek/ametek-2026-06-20T171929.png
security:
- kind: authentication
  name: AMETEK Authentication
  slug: ametek-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AMETEK Domain Security
  slug: ametek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ametek-monitor-ups-health
  slug: ametek-monitor-ups-health
  url: https://artifacts.apis.io/ametek/skills/ametek-monitor-ups-health.md
slug: ametek
tags:
- Electronic Instruments
- Test and Measurement
- Aerospace
- Energy
- Industrial
- Medical Instruments
- Precision Motion Control
- Manufacturing
- Fortune 1000
use_cases:
- description: Test and measurement instrumentation for aerospace and defense component and system validation across critical performance parameters.
  name: Aerospace and Defense Testing
- description: Process monitoring and analytical instrumentation for oil and gas, power generation, and renewable energy applications.
  name: Energy Industry Monitoring
- description: Precision motion control and specialized components supporting medical device manufacturers and healthcare equipment applications.
  name: Medical Device Manufacturing
- description: Electromechanical devices and precision motion control for factory automation, robotics, and industrial process control.
  name: Industrial Automation
- description: Advanced analytical instruments for scientific research, quality control, and materials characterization in laboratory environments.
  name: Research and Laboratory Analysis
- description: Power management and monitoring solutions for data center operators managing complex energy and thermal challenges.
  name: Data Center Infrastructure
website: https://www.ametek.com/
---
