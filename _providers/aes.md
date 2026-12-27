---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
api_count: 2
apis:
- description: Mosaic is an AI-powered intelligent bidding application developed by Fluence (an AES and Siemens company) for optimizing energy market participation. Mosaic automates bidding strategies for battery en
  name: Fluence Mosaic API
  slug: fluence-mosaic-api
- description: Nispera is an asset performance management software platform by Fluence (an AES and Siemens company) for optimizing the performance of renewable energy and battery storage assets. Nispera provides mon
  name: Fluence Nispera API
  slug: fluence-nispera-api
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/aes/plans/aes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aes/rate-limits/aes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aes/finops/aes-finops.yml
  title: ''
  type: FinOps
  url: finops/aes-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.aes.com/
- group: auth
  href: https://artifacts.apis.io/aes/security/aes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aes-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aes/llms/aes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aes-llms.txt
- group: design
  href: https://artifacts.apis.io/aes/conformance/aes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aes-conformance.yml
- group: design
  href: https://artifacts.apis.io/aes/lifecycle/aes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aes-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aes/conventions/aes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aes-conventions.yml
- group: auth
  title: AES Global Ethics and Compliance
  type: Compliance
  url: https://www.aes.com/about-us/our-people/ethics-and-compliance
- group: operate
  title: Contact the AES clean energy solutions team
  type: Support
  url: https://www.aes.com/customer-contact-form
- group: docs
  title: FERC-registered AES entities and standards-of-conduct posting
  type: Documentation
  url: https://www.aes.com/ferc-registered-entities
- group: start
  title: ''
  type: Portal
  url: https://www.aes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aes.com/about-aes
- group: company
  title: ''
  type: Blog
  url: https://www.aes.com/newsroom
- group: start
  title: Investor Relations
  type: Portal
  url: https://www.aes.com/investors
- group: start
  title: Careers
  type: Portal
  url: https://www.aes.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aes.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aes.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.aes.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aes-corporation/
- group: start
  title: Fluence Energy
  type: Portal
  url: https://fluenceenergy.com
- group: commercial
  href: https://artifacts.apis.io/aes/terms/aes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aes/privacy/aes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aes/eligibility/aes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aes/ai-preferences/aes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aes/data-license/aes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aes-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: AES Corporation runs no developer program at all — its 485-URL sitemap contains no developer, API or documentation section, and the one host that ever looked like an API, api.aes.com, is now a dangling CNAME to a decommissioned Azure App Service (microgridenergy-api.azurewebsites.net, NXDOMAIN), so the only machine-readable contract AES ever had has been retired without notice.
  evidence:
  - status: 404
    url: https://www.aes.com/openapi.json
  - status: 404
    url: https://www.aes.com/.well-known/api-catalog
  - status: 404
    url: https://www.aes.com/.well-known/agent-card.json
  - status: 200
    url: https://www.aes.com/sitemap.xml
  - status: 0
    url: https://api.aes.com/
  - status: 404
    url: https://fluenceenergy.com/openapi.json
  - status: 404
    url: https://www.aesindiana.com/openapi.json
  - status: 404
    url: https://www.aesohio.com/openapi.json
  reason: no-developer-program
  state: none
created: '2025-03-01'
description: The AES Corporation is a Fortune 500 global energy company that generates and distributes electrical power. AES operates a diverse portfolio of renewable, thermal, LNG, and battery storage facilities across multiple countries, serving utilities, industrial facilities, and end users. AES is the largest global supplier of clean energy to corporations in the Americas and operates 34.7 GW globally with $12.2 billion in annual revenue. The company serves 18.7 million household equivalents through utilities in Indiana, Ohio, and El Salvador. AES also co-founded Fluence Energy, a leading energy storage and software platform company.
features:
- description: AES is the largest global supplier of clean energy to corporations in the Americas, offering renewable energy from solar, wind, and hydro sources through long-term power purchase agreements.
  name: Carbon-Free Energy Supply
- description: Natural gas and LNG infrastructure providing reliable backup power and grid stability to complement intermittent renewable energy sources.
  name: Flexible Capacity
- description: Large-scale battery energy storage systems for grid stabilization, renewable integration, and energy arbitrage through Fluence, a joint venture with Siemens.
  name: Battery Energy Storage
- description: Transmission, distribution, and digital solutions for optimizing electricity delivery networks across AES utility operations in the US and Latin America.
  name: Grid Infrastructure
- description: Maximo, an AI-enabled solar installation robot, and AI safety platforms deployed across US operations to improve efficiency and reduce incident response time.
  name: AI-Powered Operations
- description: AI and machine learning digital platform developed by Fluence for intelligent asset optimization of energy storage and renewable generation facilities.
  name: Fluence IQ Platform
- description: Mosaic intelligent bidding application and Nispera asset performance management software enabling data-driven energy market participation and O&M optimization.
  name: Energy Market Software
- description: AES Indiana and AES Ohio provide regulated electric service to over 2.7 million customers with digital customer portals for account management.
  name: Regulated Utilities
finops:
- has_sources: true
  method: generated
  name: AES Finops
  primary_unit: ''
  service_category: Energy / Asset Management Software
  slug: aes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aes.png
integrations:
- description: AES co-founded Fluence Energy with Siemens to provide leading energy storage products and software platforms including Mosaic and Nispera.
  name: Fluence Energy
- description: Partnership with Google for 24/7 renewable energy commitments supporting data center operations with carbon-free electricity.
  name: Google
- description: Joint venture partner in Fluence Energy providing grid-scale battery storage systems and energy market optimization software.
  name: Siemens
- description: Participation in Midcontinent and PJM wholesale electricity markets through AES Indiana and AES Ohio utility operations.
  name: MISO and PJM Markets
layout: provider
modified: '2026-08-30'
name: AES
nav: Providers
network: true
overview: 'AES is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Power Generation, Renewable Energy, Battery Storage, and Utility.


  AES''s developer surface includes support, documentation, developer portal, engineering blog, and 23 more developer resources.'
plans:
- name: AES Plans Pricing
  plan_count: 0
  slug: aes-plans-pricing
press:
- date: ''
  title: AES partners with AI Fund to accelerate AI-driven energy ...
  url: https://www.latitudemedia.com/industry-news/aes-partners-with-ai-fund-to-accelerate-ai-driven-energy-solutions/
- date: ''
  title: 'AES'' AI: Accelerating Renewable Energy Solutions'
  url: https://www.aes.com/about-us/innovation/ai-fund
- date: ''
  title: energy innovation at aes
  url: https://www.aes.com/about-us/innovation
- date: ''
  title: Haven Safety AI Launches AI-Native Safety Intelligence ...
  url: https://www.blufftontoday.com/press-release/story/52645/haven-safety-ai-launches-ai-native-safety-intelligence-platform-co-founded-with-the-aes-corporation-and-ai-fund/
- date: ''
  title: AES Deploys AI Safety Platform in U.S. Operations
  url: https://www.prnewswire.com/news-releases/aes-deploys-ai-safety-platform-in-us-operations-302711682.html
random_paper: 33
rate_limits:
- limit_count: 0
  name: AES Rate Limits
  slug: aes-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 22.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aes/aes-2026-06-20T165545.png
security:
- kind: domain-security
  name: AES Domain Security
  slug: aes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AES Vulnerability Disclosure
  slug: aes-vulnerability-disclosure
  summary_line: Hackerone
slug: aes
solutions:
- description: Global clean energy development with 17.9 GW in operation and 67 GW in development, primarily solar and wind projects serving corporate and utility customers.
  name: AES Renewables
- description: Flexible thermal power plants and LNG infrastructure providing reliable capacity to complement renewable generation and support grid reliability.
  name: AES Energy Infrastructure
- description: AES Indiana and AES Ohio regulated electric utilities serving 2.7 million customers with digital customer portals and clean energy transition plans.
  name: AES Utilities
- description: Innovation group developing next-generation energy solutions including AI-powered robotics, advanced energy storage, and grid modernization technologies.
  name: AES New Energy Technologies
tags:
- Energy
- Power Generation
- Renewable Energy
- Battery Storage
- Utility
- Clean Energy
- Fortune 500
use_cases:
- description: Companies seeking carbon-free electricity through power purchase agreements with AES to meet sustainability goals and RE100 commitments.
  name: Corporate Renewable Energy Procurement
- description: Utilities and grid operators deploying Fluence battery energy storage systems to balance supply and demand, provide frequency regulation, and integrate renewables.
  name: Energy Storage for Grid Stability
- description: Storage asset owners using Fluence Mosaic to automate bidding in wholesale electricity markets and maximize revenue from battery storage resources.
  name: Energy Market Revenue Optimization
- description: Solar and wind operators using Fluence Nispera to monitor asset health, optimize energy yield, and reduce operations and maintenance costs.
  name: Renewable Asset Performance Management
- description: Hyperscale technology companies partnering with AES for 24/7 carbon-free electricity to power data centers and meet sustainability commitments.
  name: Data Center Power
- description: Industrial facilities transitioning from fossil fuels to renewable energy through AES clean energy supply agreements and behind-the-meter storage.
  name: Industrial Decarbonization
website: https://www.aes.com/
---
