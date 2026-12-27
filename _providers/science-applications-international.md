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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.saic.com/who-we-are/newsroom
- group: auth
  href: https://artifacts.apis.io/science-applications-international/security/science-applications-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/science-applications-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saic-oss
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saicinc
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Science_Applications_International_Corporation
- group: other
  title: ''
  type: Open Source
  url: https://github.com/saic-oss/anvil
- group: other
  title: ''
  type: Open Source
  url: https://github.com/saic-oss/terraform-k8s-devsecops-sandbox
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/science-applications-international/refs/heads/main/vocabulary/science-applications-international-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/science-applications-international/refs/heads/main/json-ld/science-applications-international-context.jsonld
created: '2026-05-02'
description: Science Applications International Corporation (SAIC) is a leading American technology integrator providing full life cycle services and solutions in the technical, engineering, and enterprise information technology markets. Headquartered in Reston, Virginia, SAIC serves the U.S. federal government with approximately $7.4 billion in annual revenues. The company delivers IT modernization, cloud computing, digital transformation, cybersecurity, AI/ML, and data analytics solutions primarily for defense, intelligence, and civilian government customers. SAIC's open source presence is at github.com/saic-oss with DevSecOps tools including Anvil (CI/CD container) and terraform modules for Kubernetes sandboxes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/science-applications-international.png
jsonld:
- class_count: 28
  name: Science Applications International Context
  property_count: 2
  slug: science-applications-international-context
layout: provider
modified: '2026-10-06'
name: Science Applications International Corporation (SAIC)
nav: Providers
network: true
overview: 'Science Applications International Corporation (SAIC) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government IT, Defense Technology, Digital Transformation, Cybersecurity, and Cloud Computing.


  The Science Applications International Corporation (SAIC) catalog on APIs.io includes 1 JSON-LD context.


  Science Applications International Corporation (SAIC)''s developer surface includes engineering blog and 9 more developer resources.'
press:
- date: ''
  title: Science Applications International — $59M Raised
  url: https://www.startuphub.ai/startups/science-applications-international
- date: ''
  title: SAIC Announces New Data and AI Features To Improve ...
  url: https://investors.saic.com/news-releases/news-release-details/saic-announces-new-data-and-ai-features-improve-government
- date: ''
  title: Science Applications International Corporation (SAIC)
  url: https://finance.yahoo.com/quote/SAIC/
- date: ''
  title: SAIC Employees Embrace Generative AI with the Launch ...
  url: https://www.businesswire.com/news/home/20240530732829/en/SAIC-Employees-Embrace-Generative-AI-with-the-Launch-of-Tenjin-GPT
- date: ''
  title: Science Applications International Corp Company Profile
  url: https://www.globaldata.com/company-profile/science-applications-international-corp/
random_paper: 27
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 13.3
      score: 6.4
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/science-applications-international/science-applications-international-2026-06-20T193532.png
security:
- kind: domain-security
  name: Science Applications International Corporation (SAIC) Domain Security
  slug: science-applications-international-domain-security
  summary_line: TLSv1.3 · DMARC
slug: science-applications-international
tags:
- Government IT
- Defense Technology
- Digital Transformation
- Cybersecurity
- Cloud Computing
- Fortune 500
- Federal Government
- Artificial Intelligence
website: https://www.saic.com/
---
