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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ABM Connect is a data intelligence platform that unifies facility, financial, equipment, IoT, and service-delivery data into a real-time, action-focused view. It aggregates data from front-line team m
  name: ABM Connect
  slug: abm-connect
artifact_total: 24
common:
- group: operate
  href: https://artifacts.apis.io/abm-industries/rate-limits/abm-industries-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abm-industries-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/abm-industries/security/abm-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abm-industries-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/abm-industries/llms/abm-industries-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abm-industries-llms.txt
- group: agent
  href: https://artifacts.apis.io/abm-industries/well-known/abm-industries-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abm-industries-well-known.yml
- group: design
  href: https://artifacts.apis.io/abm-industries/conformance/abm-industries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abm-industries-conformance.yml
- group: design
  href: https://artifacts.apis.io/abm-industries/lifecycle/abm-industries-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/abm-industries-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/abm-industries/packages/abm-industries-packages.yml
  title: ''
  type: Packages
  url: packages/abm-industries-packages.yml
- group: commercial
  href: https://artifacts.apis.io/abm-industries/plans/abm-industries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abm-industries-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/abm-industries/finops/abm-industries-finops.yml
  title: ''
  type: FinOps
  url: finops/abm-industries-finops.yml
- group: design
  href: https://artifacts.apis.io/abm-industries/vocabulary/abm-industries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abm-industries-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/abm-industries/json-ld/abm-industries-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abm-industries-context.jsonld
- group: company
  title: ''
  type: Website
  url: https://www.abm.com/
- group: start
  title: ''
  type: Portal
  url: https://connect.abm.com/
- group: company
  title: ''
  type: Blog
  url: https://www.abm.com/perspectives
- group: operate
  title: ''
  type: Contact
  url: https://www.abm.com/contact/general-inquiries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abm.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abm.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abm-industries/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ABMindustries
- group: commercial
  href: https://artifacts.apis.io/abm-industries/terms/abm-industries-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abm-industries-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abm-industries/privacy/abm-industries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abm-industries-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abm-industries/eligibility/abm-industries-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abm-industries-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/abm-industries/data-license/abm-industries-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abm-industries-data-license.yml
created: '2026-03-21'
description: ABM Industries provides facility, engineering and infrastructure, and mobility solutions helping organizations with health and safety, resilience, productivity, and sustainability. ABM serves over 100,000 employees across industries including aerospace, aviation, commercial real estate, data centers, healthcare, and more. ABM Connect is their data intelligence platform that unifies facility, financial, equipment, IoT, and service-delivery data.
features:
- description: Client-facing dashboards with real-time KPIs, daily scope reports, invoices, and work-order history.
  name: Real-Time Facility Dashboards
- description: Mobile app for clock-in, task routing by scope of work, training access, compliance tracking, and supervisor communication.
  name: Mobile Team Member App
- description: Proactive alerts for unexpected call-outs, late tasks, or failed inspections with immediate task reassignment capabilities.
  name: Operational Intelligence
- description: Configurable analytics tailored to client needs with IoT Hub integration, customizable algorithms, and smart routing solutions.
  name: Advanced Analytics
- description: Proprietary IoT Hub for aggregating space data and sensor information from connected facility devices.
  name: IoT Hub Integration
- description: Aggregates BI, CMMS, energy, engineering, financial, and service delivery data from multiple sources into a centralized stack.
  name: Data Aggregation
finops:
- has_sources: true
  method: generated
  name: ABM Industries Finops
  primary_unit: ''
  service_category: Facilities Management
  slug: abm-industries-finops
  template: false
image: /assets/icons/abm-industries.png
integrations:
- description: Open API integration with Computerized Maintenance Management Systems for work order and asset tracking.
  name: CMMS Integration
- description: Integration with IoT sensors and smart building systems via ABM Connect IoT Hub.
  name: IoT Sensor Platforms
- description: ABM Connect aggregates data from third-party APIs for comprehensive facility intelligence.
  name: Third-Party Data APIs
jsonld:
- class_count: 40
  name: Abm Industries Context
  property_count: 17
  slug: abm-industries-context
layout: provider
modified: '2026-08-29'
name: ABM Industries
nav: Providers
network: true
overview: 'ABM Industries is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Facilities Management, Engineering, Infrastructure, Mobility, and Fortune 500.


  The ABM Industries catalog on APIs.io includes 1 JSON-LD context.


  ABM Industries'' developer surface includes developer portal, engineering blog, YouTube channel, and 20 more developer resources.'
plans:
- name: ABM Industries Plans Pricing
  plan_count: 0
  slug: abm-industries-plans-pricing
press:
- date: ''
  title: AI-Driven Solutions & Strategies in Facilities Management
  url: https://www.abm.com/perspectives/ai-driven-facility-management-strategies-webinar
- date: ''
  title: ABM Industries
  url: https://www.facebook.com/ABMIndustries/posts/what-role-does-ai-play-for-a-facility-solutions-provider-like-abm-in-the-latest-/1466518238842988/
- date: ''
  title: 'AI in Facilities: Data-Driven Strategies'
  url: https://www.abm.com/perspectives/ai-data-readiness-best-practices-facility-management
- date: ''
  title: ABM Industries Incorporated Stock Report
  url: https://www.roic.ai/quote/ABM/classic
- date: ''
  title: ABM Expands Position and Capabilities in Fast-Growing ...
  url: https://investor.abm.com/news-releases/news-release-details/abm-expands-position-and-capabilities-fast-growing-data-center
random_paper: 7
rate_limits:
- limit_count: 0
  name: ABM Industries Rate Limits
  slug: abm-industries-rate-limits
scopes:
- name: ABM Industries Scopes
  scope_count: 2
  slug: abm-industries-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 17.5
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abm-industries/abm-industries-2026-06-20T163238.png
security:
- kind: authentication
  name: ABM Industries Authentication
  slug: abm-industries-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ABM Industries Domain Security
  slug: abm-industries-domain-security
  summary_line: TLSv1.3 · DMARC
slug: abm-industries
tags:
- Facilities Management
- Engineering
- Infrastructure
- Mobility
- Fortune 500
use_cases:
- description: Manage cleaning, maintenance, and support services across commercial and institutional facilities.
  name: Facility Operations Management
- description: Operations and maintenance for HVAC, mechanical, and infrastructure systems.
  name: Engineering and HVAC Maintenance
- description: Electric vehicle charging infrastructure deployment and management for commercial properties.
  name: eMobility and Electrification
- description: Specialized services for data centers and mission-critical infrastructure requiring high reliability.
  name: Mission Critical Facilities
- description: Environmental services and engineering solutions tailored to healthcare environments with compliance requirements.
  name: Healthcare Facility Management
- description: Facility and ground support services for airports and airline operations.
  name: Aviation Ground Support
- description: Energy efficiency and sustainability programs to reduce carbon footprint and operational costs.
  name: Sustainability Programs
website: https://www.abm.com/
---
