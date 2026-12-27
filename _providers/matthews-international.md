---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/matthews-international/finops/matthews-international-finops.yml
  title: ''
  type: FinOps
  url: finops/matthews-international-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.matw.com/
- group: company
  title: ''
  type: Website
  url: https://www.matw.com
- group: company
  title: ''
  type: About
  url: https://www.matw.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.matw.com/news-media
- group: operate
  title: ''
  type: ContactUs
  url: https://www.matw.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.matw.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matw.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matw.com/terms-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/matthews-international
- group: auth
  href: https://artifacts.apis.io/matthews-international/security/matthews-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matthews-international-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/matthews-international/plans/matthews-international-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matthews-international-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/matthews-international/rate-limits/matthews-international-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matthews-international-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/matthews-international/llms/matthews-international-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matthews-international-llms.txt
- group: commercial
  href: https://artifacts.apis.io/matthews-international/terms/matthews-international-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matthews-international-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matthews-international/privacy/matthews-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matthews-international-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matthews-international/eligibility/matthews-international-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matthews-international-eligibility.yml
coverage:
  checked: '2026-08-13'
  detail: Matthews International is a 175-year-old manufacturer of memorial products, cremation equipment and industrial marking systems with no developer program of any kind — the api.matw.com and developer.matw.com hosts this profile carried were scaffold values that are both NXDOMAIN, matw.com serves no robots.txt and a 368-URL sitemap with not one developer, API or documentation page, and the only integration surface it markets is the MPERIA controller's on-premises XML / command-line protocol over Ethernet or RS-232, documented in equipment datasheets rather than a public reference.
  evidence:
  - status: 0
    url: https://developer.matw.com/
  - status: 0
    url: https://api.matw.com/
  - status: 404
    url: https://www.matw.com/openapi.json
  - status: 404
    url: https://www.matw.com/llms.txt
  - status: 404
    url: https://www.matw.com/.well-known/api-catalog
  - status: 404
    url: https://www.matw.com/.well-known/agent-card.json
  - status: 404
    url: https://matthewsmarking.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/matthewsintl
  - status: 200
    url: https://www.matw.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-04-19'
description: 'Matthews International Corporation (NASDAQ: MATW) is a Pittsburgh, Pennsylvania diversified manufacturer founded in 1850 and reporting in three segments. Memorialization covers bronze and granite memorials, caskets, cremation-related products and cremation and incineration equipment for the cemetery and funeral home industries, sold through Matthews Aurora Funeral Solutions and Matthews Environmental Solutions. Industrial Technologies covers product identification — the Matthews Marking Systems marking and coding business and its MPERIA controller platform — plus the design, manufacture and service of custom energy storage solutions including dry-battery-electrode coating and converting lines. Brand Solutions is now a 40% ownership interest in Propelis Group, the entity formed on 1 May 2025 when Matthews contributed the majority of its SGK brand business; the company sold its warehouse automation business (Matthews Automation Solutions — Pyramid, Compass and Lightning Pick)
  to Duravant on 31 December 2025. Matthews is a manufacturer rather than a software vendor: it operates no public developer program and publishes no API documentation, SDK, package, CLI, MCP server, agent card or machine-readable specification. The MPERIA controller sold with its marking and coding equipment markets a "common API" for ERP, WMS, MES and PLC integration, but that is an on-premises XML or command-line protocol carried over Ethernet or RS-232 and documented only in sales collateral — not a public web API.'
finops:
- has_sources: true
  method: generated
  name: Matthews International Finops
  primary_unit: ''
  service_category: Industrial / B2B Solutions
  slug: matthews-international-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matthews-international.png
layout: provider
modified: '2026-08-13'
name: Matthews International
nav: Providers
network: true
overview: 'Matthews International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Memorialization, Branding, Industrial, Manufacturing, and Marking and Coding.


  Matthews International''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Matthews International Plans Pricing
  plan_count: 1
  slug: matthews-international-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Matthews International Rate Limits
  slug: matthews-international-rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 19.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 16.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matthews-international/matthews-international-2026-06-20T185042.png
security:
- kind: domain-security
  name: Matthews International Domain Security
  slug: matthews-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matthews-international
tags:
- Memorialization
- Branding
- Industrial
- Manufacturing
- Marking and Coding
- Energy Storage
- Funeral Services
- Company
website: https://www.matw.com
---
