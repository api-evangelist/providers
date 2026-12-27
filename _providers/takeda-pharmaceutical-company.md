---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/security/takeda-pharmaceutical-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takeda-pharmaceutical-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.takeda.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.takeda.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.takeda.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.takeda.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.takeda.com/newsroom/press-releases/
- group: agent
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/llms/takeda-pharmaceutical-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/takeda-pharmaceutical-company-llms.txt
- group: design
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/conformance/takeda-pharmaceutical-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/takeda-pharmaceutical-company-conformance.yml
- group: build
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/packages/takeda-pharmaceutical-company-packages.yml
  title: ''
  type: Packages
  url: packages/takeda-pharmaceutical-company-packages.yml
- group: commercial
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/plans/takeda-pharmaceutical-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/takeda-pharmaceutical-company-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/rate-limits/takeda-pharmaceutical-company-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/takeda-pharmaceutical-company-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/terms/takeda-pharmaceutical-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/takeda-pharmaceutical-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/eligibility/takeda-pharmaceutical-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/takeda-pharmaceutical-company-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/takeda-pharmaceutical-company/data-license/takeda-pharmaceutical-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/takeda-pharmaceutical-company-data-license.yml
coverage:
  checked: '2026-09-13'
  detail: 'Takeda runs large internal API platforms - AWS AppSync GraphQL for its data scientists, a PingFederate workforce IdP that robots.txt disallows - but exposes none of it outward: developer.takeda.com and api.takeda.com do not resolve at all, the corporate site 404s every well-known path, and the only supplier integration Takeda names is a third-party Apex Analytix payments portal, so there is no developer programme to gate or to read.'
  evidence:
  - status: 0
    url: https://developer.takeda.com/
  - status: 0
    url: https://api.takeda.com/
  - status: 404
    url: https://www.takeda.com/openapi.json
  - status: 404
    url: https://www.takeda.com/.well-known/api-catalog
  - status: 404
    url: https://www.takeda.com/.well-known/security.txt
  - status: 200
    url: https://www.takeda.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-13'
description: 'Takeda Pharmaceutical Company Limited is a Japanese multinational biopharmaceutical company headquartered in Tokyo, founded in 1781 and listed on the Tokyo Stock Exchange (4502) and the New York Stock Exchange (TAK). It is the largest pharmaceutical company in Japan and Asia, and operates globally across oncology, rare genetic and hematologic diseases, neuroscience, gastroenterology, plasma-derived therapies and vaccines, a portfolio substantially expanded by its 2019 acquisition of Shire. Takeda is a software consumer rather than a software vendor: it runs large internal API and data platforms, but publishes no public developer program, API reference or machine-readable contract. The one machine-readable document it does serve to automated clients is an llms.txt at its corporate root, which indexes its verified country websites and states an explicit LLM usage and attribution policy.'
layout: provider
modified: '2026-09-13'
name: Takeda Pharmaceutical Company
nav: Providers
network: true
overview: 'Takeda Pharmaceutical Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Healthcare, Life Sciences, and Biotechnology.


  Takeda Pharmaceutical Company''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Takeda Pharmaceutical Company Plans Pricing
  plan_count: 0
  slug: takeda-pharmaceutical-company-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Takeda Pharmaceutical Company Rate Limits
  slug: takeda-pharmaceutical-company-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 13.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/takeda-pharmaceutical-company/takeda-pharmaceutical-company-2026-10-11T130627.png
security:
- kind: domain-security
  name: Takeda Pharmaceutical Company Domain Security
  slug: takeda-pharmaceutical-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: takeda-pharmaceutical-company
tags:
- Company
- Pharmaceuticals
- Healthcare
- Life Sciences
- Biotechnology
- Clinical Trials
- Japan
website: https://www.takeda.com/
---
