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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/zapata-computing/security/zapata-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zapata-computing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zapataquantum.com/
- group: operate
  title: ''
  type: Support
  url: https://zapataquantum.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zapataquantum.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zapataquantum.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zapatacomputing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zapata-engineering
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/zapata-engineering/orquestra-sdk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zapata-quantum/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.zapataquantum.com/
- group: company
  title: ''
  type: Careers
  url: https://zapataquantum.com/careers
- group: other
  title: ''
  type: Solutions
  url: https://zapataquantum.com/solutions
- group: other
  title: ''
  type: CaseStudies
  url: https://zapataquantum.com/case-studies
- group: other
  title: ''
  type: x-ResearchPapers
  url: https://zapataquantum.com/papers
- group: other
  title: ''
  type: x-Patents
  url: https://zapataquantum.com/patents
- group: build
  href: https://artifacts.apis.io/zapata-computing/packages/zapata-computing-packages.yml
  title: ''
  type: Packages
  url: packages/zapata-computing-packages.yml
- group: build
  href: https://artifacts.apis.io/zapata-computing/packages/zapata-computing-packages.yml
  title: ''
  type: SDKs
  url: packages/zapata-computing-packages.yml
- group: build
  href: https://artifacts.apis.io/zapata-computing/cli/zapata-computing-cli.yml
  title: ''
  type: CLI
  url: cli/zapata-computing-cli.yml
- group: operate
  href: https://artifacts.apis.io/zapata-computing/changelog/zapata-computing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zapata-computing-changelog.yml
- group: design
  href: https://artifacts.apis.io/zapata-computing/lifecycle/zapata-computing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zapata-computing-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/zapata-computing/llms/zapata-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zapata-computing-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zapata-computing/plans/zapata-computing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zapata-computing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zapata-computing/rate-limits/zapata-computing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zapata-computing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zapata-computing/terms/zapata-computing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zapata-computing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zapata-computing/privacy/zapata-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zapata-computing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zapata-computing/eligibility/zapata-computing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zapata-computing-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zapata-computing/data-license/zapata-computing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zapata-computing-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Zapata Quantum sells the Orquestra platform as a delivered enterprise engagement — every call to action on zapataquantum.com routes to /contact, there is no /docs, /developers or /pricing route, and the only documentation host the company ever named, docs.orquestra.io, is now NXDOMAIN; the Apache-2.0 Orquestra Python libraries on PyPI are research/workflow packages, not clients for any API the company publishes.
  evidence:
  - status: 404
    url: https://zapataquantum.com/docs
  - status: 404
    url: https://zapataquantum.com/openapi.json
  - status: 404
    url: https://zapataquantum.com/.well-known/api-catalog
  - status: 0
    url: https://docs.orquestra.io/
  - status: 200
    url: https://zapataquantum.com/solutions
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: Zapata Quantum, Inc. (formerly Zapata Computing, and briefly Zapata AI) is a Boston-based, hardware-agnostic quantum software company spun out of a Harvard quantum computing lab in 2017. It sells enterprise engagements — use-case discovery, hardware-readiness assessment and quantum application development across chemistry, optimization, simulation and machine learning — around its Orquestra platform, and publishes the Orquestra Workflow SDK stack as Apache-2.0 open source. The company ceased operations in October 2024 after a debt acceleration, restructured through 2025, and relaunched under the Zapata Quantum name in 2026. It publishes no public API, developer portal, API reference or self-serve signup; its only machine-readable developer surface is the Orquestra Python package stack on PyPI and the `orq` CLI, both frozen at their October 2024 releases.
image: https://cdn.prod.website-files.com/68f2930870a8ae51b3d5b41b/68f5648b504a85f46118b931_zapata-fav256.png
layout: provider
modified: '2026-09-05'
name: Zapata Quantum
nav: Providers
network: true
overview: 'Zapata Quantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Computing, Quantum Software, Artificial Intelligence, and Scientific Computing.


  Zapata Quantum''s developer surface includes support, CLI, changelog, and 24 more developer resources.'
plans:
- name: Zapata Quantum Plans Pricing
  plan_count: 0
  slug: zapata-computing-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Zapata Quantum Rate Limits
  slug: zapata-computing-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 18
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zapata-computing/zapata-computing-2026-10-11T194945.png
security:
- kind: domain-security
  name: Zapata Quantum Domain Security
  slug: zapata-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zapata-computing
tags:
- Company
- Quantum Computing
- Quantum Software
- Artificial Intelligence
- Scientific Computing
- Workflow Orchestration
- Enterprise Software
- Open Source
- Research
website: https://zapataquantum.com/
---
