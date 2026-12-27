---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - rate-limits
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
- description: PipeInsights is AECOM's cloud-based SaaS solution for AI-powered sewer inspection analysis. It enables municipalities and utilities to upload sewer inspection footage, perform QA/QC defect coding, aut
  name: AECOM PipeInsights API
  slug: aecom-pipeinsights-api
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/aecom/finops/aecom-finops.yml
  title: ''
  type: FinOps
  url: finops/aecom-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aecom.com/
- group: auth
  href: https://artifacts.apis.io/aecom/security/aecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aecom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aecom/llms/aecom-llms.txt
  title: AECOM Insights llms.txt (captured verbatim from https://insights.aecom.com/llms.txt)
  type: LLMsTxt
  url: llms/aecom-llms.txt
- group: build
  href: https://artifacts.apis.io/aecom/packages/aecom-packages.yml
  title: ''
  type: Packages
  url: packages/aecom-packages.yml
- group: commercial
  href: https://artifacts.apis.io/aecom/plans/aecom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aecom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aecom/rate-limits/aecom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aecom-rate-limits.yml
- group: agent
  title: llms.txt served by AECOM Insights
  type: LLMsTxt
  url: https://insights.aecom.com/llms.txt
- group: other
  title: ''
  type: Products
  url: https://digital.aecom.com/products/
- group: commercial
  title: Ethics & Compliance
  type: Legal
  url: https://aecom.com/about-us/ethics/
- group: start
  title: ''
  type: Portal
  url: https://aecom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aecom.com/services/
- group: start
  title: Digital AECOM
  type: Portal
  url: https://digital.aecom.com
- group: company
  title: ''
  type: Blog
  url: https://insights.aecom.com/
- group: company
  title: ''
  type: Careers
  url: https://aecom.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aecom.com/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aecom.com/privacy-policy/
- group: commercial
  title: ''
  type: Legal
  url: https://aecom.com/website-cookie-policy/
- group: start
  title: Investor Relations
  type: Portal
  url: https://investors.aecom.com
- group: operate
  title: ''
  type: Contact
  url: https://aecom.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aecom/
- group: commercial
  href: https://artifacts.apis.io/aecom/terms/aecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aecom/privacy/aecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aecom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aecom/eligibility/aecom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aecom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aecom/data-license/aecom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aecom-data-license.yml
created: '2026-03-21'
description: AECOM is a global infrastructure consulting firm providing professional services across planning, design, engineering, program management, and construction management for clients in transportation, water, energy, and the environment. AECOM operates in over 150 countries and is listed on the NYSE as ACM. The firm serves governments, businesses, and organizations worldwide, delivering integrated lifecycle solutions from advisory and design through construction and operations.
features:
- description: A suite of cloud-based SaaS solutions and digital tools that help clients accelerate their digital journeys and achieve better project outcomes in infrastructure delivery.
  name: Digital AECOM Platform
- description: AI-powered sewer inspection analysis platform available on Microsoft Azure Marketplace that automates defect coding and generates infrastructure rehabilitation strategies.
  name: PipeInsights
- description: Digital program management capabilities for large-scale infrastructure programs enabling real-time visibility into project portfolios, budgets, and schedules.
  name: Program Management
- description: Digital tools for environmental data collection, analysis, and reporting to support environmental impact assessments, remediation tracking, and sustainability reporting.
  name: Environmental Intelligence
- description: Data analytics and visualization tools for infrastructure asset management, helping clients make data-driven decisions about maintenance and capital investment.
  name: Infrastructure Analytics
- description: Building Information Modeling and digital project delivery tools integrated into engineering and design workflows across transportation, buildings, and water projects.
  name: BIM and Digital Delivery
finops:
- has_sources: true
  method: generated
  name: AECOM Finops
  primary_unit: ''
  service_category: Engineering and Infrastructure Services
  slug: aecom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aecom.png
integrations:
- description: AECOM Digital products including PipeInsights are available through the Microsoft Azure Marketplace for enterprise cloud deployment.
  name: Microsoft Azure
- description: Integration with Bentley infrastructure engineering software for BIM and digital delivery workflows.
  name: Bentley Systems
- description: Integration with Autodesk design and construction platforms including Civil 3D, Revit, and BIM 360 for engineering project delivery.
  name: Autodesk
- description: Integration with Esri GIS platforms for spatial data analysis, environmental mapping, and infrastructure asset management.
  name: Esri ArcGIS
jsonld:
- class_count: 23
  name: Aecom Context
  property_count: 13
  slug: aecom-context
layout: provider
modified: '2026-08-30'
name: AECOM
nav: Providers
network: true
overview: 'AECOM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Infrastructure, Construction, Environmental Services, and Transportation.


  The AECOM catalog on APIs.io includes 1 JSON-LD context.


  AECOM''s developer surface includes legal docs, developer portal, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: AECOM Plans Pricing
  plan_count: 0
  slug: aecom-plans-pricing
press:
- date: ''
  title: Aecom earnings on deck as AI strategy faces investor test
  url: https://www.investing.com/news/earnings/aecom-earnings-on-deck-as-ai-strategy-faces-investor-test-93CH-4494573
- date: ''
  title: AI TOOL LAUNCHED TO PROTECT NATURE DURING ...
  url: https://www.prnewswire.com/in/news-releases/ai-tool-launched-to-protect-nature-during-infrastructure-development-302259094.html
- date: ''
  title: Press Releases
  url: https://aecom.com/press-releases/
- date: ''
  title: AECOM announces increased financial targets built on ...
  url: https://investors.aecom.com/news-releases/news-release-details/aecom-announces-increased-financial-targets-built-further
- date: ''
  title: How AECOM, Nine and Urbis are reshaping creativity with AI
  url: https://blog.adobe.com/en/publish/2025/07/17/how-aecom-nine-and-urbis-are-reshaping-creativity-with-ai
random_paper: 37
rate_limits:
- limit_count: 0
  name: AECOM Rate Limits
  slug: aecom-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aecom/aecom-2026-06-20T165431.png
security:
- kind: domain-security
  name: AECOM Domain Security
  slug: aecom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aecom
solutions:
- description: End-to-end transportation infrastructure consulting for roads, bridges, railways, airports, and transit systems.
  name: Transportation
- description: Water and wastewater engineering services including treatment, distribution, collection, and stormwater management with digital asset management tools.
  name: Water
- description: Environmental consulting, remediation, and restoration services with digital data management platforms.
  name: Environment
- description: Architecture, design, and engineering services for government, commercial, healthcare, and education facilities with BIM-based delivery.
  name: Buildings
- description: Energy transition consulting and infrastructure engineering for power generation, transmission, distribution, and renewable energy projects.
  name: Energy
tags:
- Engineering
- Infrastructure
- Construction
- Environmental Services
- Transportation
- Fortune 500
use_cases:
- description: Use PipeInsights to automate sewer inspection defect coding, prioritize rehabilitation, and reduce costs for municipal water utilities.
  name: Sewer System Asset Management
- description: Digital planning and design tools supporting road, rail, airport, and transit infrastructure projects from concept through delivery.
  name: Transportation Infrastructure Planning
- description: Digital platforms for tracking environmental remediation programs including site characterization, contaminant monitoring, and regulatory compliance reporting.
  name: Environmental Remediation Management
- description: Creating digital representations of water and wastewater infrastructure for operational optimization, predictive maintenance, and resilience planning.
  name: Water System Digital Twin
- description: Tools for measuring, reporting, and improving the sustainability performance of infrastructure projects and assets.
  name: Sustainable Infrastructure Reporting
website: https://aecom.com/
---
