---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.armstrongceilings.com'', ''status'': 302, ''note'': ''armstrongceilings.com and armstrongworldindustries.com both redirect to https://www.armstrong.com/, whose page title is "Armstrong World Industries | Armstrong Ceilings & Walls Solutions" — same company, a domain consolidation onto armstrong.com (re-probed 2026-09-18); Website pointer moved to the canonical host''}'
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
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/armstrong-world-industries/security/armstrong-world-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armstrong-world-industries-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/armstrong-world-industries
- group: company
  title: ''
  type: Website
  url: https://www.armstrong.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.armstrongceilings.com/commercial/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armstrong.com/en-us/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.armstrong.com/en-us/terms.html
- group: company
  title: ''
  type: Blog
  url: https://www.armstrong.com/en-us/news-insights.html
- group: operate
  title: ''
  type: Support
  url: https://www.armstrong.com/en-us/contact.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArmstrongWorldIndustries
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.armstrong.com/
- group: commercial
  href: https://artifacts.apis.io/armstrong-world-industries/terms/armstrong-world-industries-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armstrong-world-industries-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armstrong-world-industries/privacy/armstrong-world-industries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armstrong-world-industries-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/armstrong-world-industries/eligibility/armstrong-world-industries-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/armstrong-world-industries-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/armstrong-world-industries/data-license/armstrong-world-industries-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/armstrong-world-industries-data-license.yml
coverage:
  checked: '2026-09-18'
  detail: 'Armstrong World Industries sells ceiling and wall systems: its corporate site (armstrongceilings.com and armstrongworldindustries.com now both redirect to www.armstrong.com) and the commercial product site publish BIM/Revit/CAD downloads and data sheets but no developer, API, OpenAPI, well-known or llms.txt surface, and its GitHub org holds four internal IT utilities (AEM/Brightcove connectors, an Akamai purge CLI, a java-saml fork), not a client library.'
  evidence:
  - status: 302
    url: https://www.armstrongceilings.com
  - status: 200
    url: https://www.armstrong.com/
  - status: 404
    url: https://www.armstrong.com/openapi.json
  - status: 404
    url: https://www.armstrong.com/.well-known/api-catalog
  - status: 404
    url: https://www.armstrong.com/llms.txt
  - status: 404
    url: https://www.armstrongceilings.com/openapi.json
  - status: 404
    url: https://www.armstrongceilings.com/.well-known/agent-card.json
  - status: 0
    url: https://api.armstrongceilings.com
  - status: 200
    url: https://api.github.com/orgs/armstrongworldindustries/repos
  reason: not-a-software-company
  state: none
created: '2026-03-23'
description: 'Armstrong World Industries (NYSE: AWI) is a leading global designer and manufacturer of innovative commercial and residential ceiling, wall, and suspension system solutions. Armstrong offers a broad portfolio of ceiling and wall products across mineral fiber, fiberglass, wood, metal, and specialty substrates for use in commercial construction and renovation projects worldwide. The company provides BIM content, product data, and specification tools for architects and designers but does not offer a public developer API.'
features:
- description: Extensive portfolio of suspended acoustic ceiling systems including mineral fiber, fiberglass, wood, metal, and specialty tile products for commercial and residential applications.
  name: Ceiling Systems
- description: Architectural wall system products including felt, wood, metal, and specialty panel systems for interior design and acoustic performance.
  name: Wall Solutions
- description: Revit families and BIM content for Armstrong ceiling and wall products available for download by architects and designers for building information modeling workflows.
  name: BIM Content Library
- description: Online product selector and specification tools allowing architects to configure ceiling systems and generate specifications and submittal documents.
  name: Product Specification Tools
- description: Customized 3D model and visualization service for complex ceiling projects, providing detailed installation drawings and visualization for contractors.
  name: PROJECTWORKS Service
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/armstrong-world-industries.png
layout: provider
modified: '2026-09-18'
name: Armstrong World Industries
nav: Providers
network: true
overview: 'Armstrong World Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Architecture, Building Materials, Ceilings, Construction, and Manufacturing.


  Armstrong World Industries'' developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
press:
- date: ''
  title: 'INVESTOR ALERT: Pomerantz Law Firm Investigates ...'
  url: https://www.prnewswire.com/news-releases/investor-alert-pomerantz-law-firm-investigates-claims-on-behalf-of-investors-of-armstrong-world-industries-inc---awi-302779561.html
- date: ''
  title: 'Armstrong''s AI Day: Insights from CIO and VP'
  url: https://www.linkedin.com/posts/armstrong-world-industries_ai-artificialintelligence-workforce-activity-7352012041030705154-ftSy
- date: ''
  title: During our first-ever AI Day, we spoke with Armstrong's Brian ...
  url: https://www.facebook.com/armstrongcommercialceilings/videos/during-our-first-ever-ai-day-we-spoke-with-armstrongs-brian-nabet-chief-informat/1128282095811177/
- date: ''
  title: Rise of data centers, energy worries expected to boost ...
  url: https://lancasteronline.com/news/local/rise-of-data-centers-energy-worries-expected-to-boost-results-of-lancaster-countys-armstrong-world/article_da01e21d-c552-48b7-ae21-6f6604bcc181.html
- date: ''
  title: ARMSTRONG WORLD INDUSTRIES INC Earnings Call ...
  url: https://www.stockinsights.ai/us/AWI/earnings-transcript/fy25-q1-ddb1
random_paper: 9
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/armstrong-world-industries/armstrong-world-industries-2026-06-20T172435.png
security:
- kind: domain-security
  name: Armstrong World Industries Domain Security
  slug: armstrong-world-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: armstrong-world-industries
tags:
- Architecture
- Building Materials
- Ceilings
- Construction
- Manufacturing
- Walls
- Fortune 1000
use_cases:
- description: Architects and designers specify Armstrong ceiling and wall systems for commercial office, education, healthcare, and hospitality projects using product selectors and specification tools.
  name: Commercial Construction Specification
- description: Building professionals download Revit families and BIM content to model Armstrong ceiling systems accurately in building information models.
  name: BIM Modeling
- description: Specify ceiling and wall products optimized for noise reduction and acoustic performance in open-plan offices, classrooms, and healthcare facilities.
  name: Acoustic Design
website: https://www.armstrong.com
---
