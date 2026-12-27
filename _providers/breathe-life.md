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
  href: https://artifacts.apis.io/breathe-life/security/breathe-life-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/breathe-life-domain-security.yml
- group: build
  href: https://artifacts.apis.io/breathe-life/packages/breathe-life-packages.yml
  title: Published packages
  type: Packages
  url: packages/breathe-life-packages.yml
- group: design
  href: https://artifacts.apis.io/breathe-life/conformance/breathe-life-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/breathe-life-conformance.yml
- group: design
  href: https://artifacts.apis.io/breathe-life/lifecycle/breathe-life-lifecycle.yml
  title: Lifecycle record
  type: Lifecycle
  url: lifecycle/breathe-life-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/breathe-life/llms/breathe-life-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/breathe-life-llms.txt
- group: company
  title: Breathe Life Website
  type: Website
  url: https://www.breathelife.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/breathe-life/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/breathelifeinsurance/
- group: build
  title: getbreathelife
  type: GitHubOrganization
  url: https://github.com/getbreathelife
- group: operate
  title: SE2 Acquires Breathe Life (2022-03-28)
  type: PressRelease
  url: https://web.archive.org/web/20220519024512/https://www.breathelife.com/se2-acquires-breathe-life-to-scale-saas-product-and-data-capabilities-for-carriers-across-the-insurance-lifecycle/
- group: other
  title: Wayback Machine snapshot (2022-10-05)
  type: Archive
  url: https://web.archive.org/web/20221005001219/https://www.breathelife.com/
- group: other
  title: Security & Privacy page (archived 2022-10-04)
  type: Archive
  url: https://web.archive.org/web/20221004232457/https://www.breathelife.com/life-insurance-security/
- group: other
  title: Privacy Policy (archived 2022-08-09)
  type: Archive
  url: https://web.archive.org/web/20220809144206/https://www.breathelife.com/privacy-policy/
- group: other
  title: Zinnia (formerly SE2)
  type: ParentCompany
  url: https://zinnia.com/
created: '2026-07-25'
description: 'Breathe Life is a Montreal, Quebec based life insurance technology company — an enterprise SaaS core-systems vendor rather than a carrier or a broker — founded in 2018 to sell life insurers a modern new-business origination and distribution platform. Its product was the Breathe Life Hybrid Origination (Hybrid Distribution) Platform, sold either end-to-end or as four separately licensable modules: Quoter, Hybrid e-App, Advisor Tools and Data Dashboards, supporting advisor-driven, consumer self-serve, or blended selling of individual life products with simple and complex underwriting paths. Its home market is Canada, and its named clients were Canadian and North American life carriers, fraternals and faith-based insurers including Teachers Life, FaithLife Financial, National Bank Insurance, National Catholic Society of Foresters and La Capitale. The company raised CAD $11.5M in August 2020 from Diagram Ventures, Real Ventures and Investissement Quebec plus angels from AXA, AIG
  and RGA, was named to the 2020 InsurTech 100, and held PCI DSS, SOC 2 Type II and SOC 3 attestations. SE2, an Eldridge business, announced its acquisition of Breathe Life on 2022-03-28; SE2 subsequently rebranded as Zinnia, and the Breathe Life site carried a "We are now part of Zinnia!" banner before being decommissioned. Its API posture is closed and now historical: as of the 2026-07-25 review Breathe Life never published a developer portal, API reference, OpenAPI or Swagger definition, Postman collection, GraphQL endpoint, webhook catalog or ACORD/AL3 conformance claim on breathelife.com, and the domain no longer serves a site at all — breathelife.com returns an nginx "Site Not Configured" 404 and www.breathelife.com returns a WP Engine "Site is not available" 404. Quote, bind, issue and FNOL existed only as capabilities inside a carrier-licensed, login-gated SaaS product, never as an addressable public API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Breathe Life
nav: Providers
network: true
overview: Breathe Life is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Life Insurance, Insurtech, and Core Systems.
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 16.6
      score: 6.2
      weight: 0.15
    base: 8.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/breathe-life/breathe-life-2026-07-25T203742.png
security:
- kind: domain-security
  name: Breathe Life Domain Security
  slug: breathe-life-domain-security
  summary_line: DMARC
slug: breathe-life
tags:
- Insurance
- Canada
- Life Insurance
- Insurtech
- Core Systems
- Policy Origination
- Quoting
- Underwriting
- Agent Tools
- Software-as-a-Service
- Acquired
website: https://www.breathelife.com/
---
