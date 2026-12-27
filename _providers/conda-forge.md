---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API hosted on api.anaconda.org that provides read access to conda-forge package metadata including package details, version lists, platform availability, download counts, licensing, and distribut
  name: Anaconda.org Package API
  slug: anacondaorg-package-api
- description: Static JSON index files served over HTTPS from conda.anaconda.org for each supported platform subdirectory (linux-64, osx-64, win-64, etc.). repodata.json and repodata.json.zst enumerate every availab
  name: conda-forge Channel Repodata API
  slug: conda-forge-channel-repodata-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/conda-forge/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/conda-forge/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conda-forge/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: auth
  href: https://artifacts.apis.io/conda-forge/security/conda-forge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conda-forge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conda-forge/security/conda-forge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conda-forge-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://conda-forge.org/docs/user/introduction/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/conda-forge
- group: operate
  title: ''
  type: Status
  url: https://conda-forge.org/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anaconda.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anaconda.com/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://conda-forge.org/news/
- group: operate
  title: ''
  type: Forums
  url: https://github.com/conda-forge/conda-forge.github.io/discussions
- group: other
  title: ''
  type: Chat
  url: https://conda-forge.zulipchat.com/
- group: operate
  title: ''
  type: Support
  url: https://github.com/conda-forge/conda-forge.github.io/issues
created: '2026-06-13'
description: conda-forge is a community-led conda package channel providing over 33,000 open-source packages for scientific computing, data science, and general Python development. The project offers programmatic access through the Anaconda.org REST API for querying package metadata, searching packages by name, retrieving version histories, and accessing distribution file details. Additionally, the conda repository format exposes repodata and channeldata JSON indices that enumerate all packages, versions, platforms, and dependency metadata across every supported architecture.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://conda-forge.org/assets/img/anvil_white.png
layout: provider
modified: '2026-06-13'
name: conda-forge
nav: Providers
network: true
overview: 'conda-forge is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Anaconda.org Package API, and 1 more. Tagged areas include Conda, Packages, Scientific Computing, Python, and Open Source.


  conda-forge''s developer surface includes getting-started guide, GitHub presence, status page, engineering blog, support, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 13
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 25.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 26.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conda-forge/conda-forge-2026-06-20T174843.png
security:
- kind: domain-security
  name: conda-forge Domain Security
  slug: conda-forge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: conda-forge Vulnerability Disclosure
  slug: conda-forge-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: conda-forge
tags:
- Conda
- Packages
- Scientific Computing
- Python
- Open Source
---
