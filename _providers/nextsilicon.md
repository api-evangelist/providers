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
- group: company
  title: ''
  type: Website
  url: https://www.nextsilicon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextsilicon
- group: company
  title: ''
  type: Blog
  url: https://www.nextsilicon.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nextsilicon.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nextsilicon.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/nextsilicon/security/nextsilicon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextsilicon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nextsilicon/terms/nextsilicon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nextsilicon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nextsilicon/privacy/nextsilicon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextsilicon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nextsilicon/eligibility/nextsilicon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nextsilicon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nextsilicon/ai-preferences/nextsilicon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nextsilicon-ai-preferences.yml
created: '2026-07-17'
description: NextSilicon is a deep-tech compute company building intelligent, software-defined acceleration hardware for high-performance computing, AI, and vector-database workloads. Its flagship Maverick-2 is a dataflow accelerator built on the Intelligent Compute Architecture (ICA) that reconfigures itself at runtime, and its Arbel product is a server-class RISC-V CPU core on TSMC process. A developer toolchain supports C/C++, FORTRAN, OpenMP, and Kokkos, with planned CUDA and HIP/ROCm paths, letting teams run existing code faster without rewrites or vendor lock-in. NextSilicon publishes no public web API, SDK registry package, or open developer portal; its documentation site is gated, so this profile captures company identity, its GitHub organization (largely upstream compiler/Kokkos forks), and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextsilicon.png
layout: provider
modified: '2026-07-20'
name: NextSilicon
nav: Providers
network: true
overview: 'NextSilicon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compute, High Performance Computing, Semiconductors, and Hardware.


  NextSilicon''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextsilicon/nextsilicon-2026-10-11T111617.png
security:
- kind: domain-security
  name: NextSilicon Domain Security
  slug: nextsilicon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextsilicon
tags:
- Company
- Compute
- High Performance Computing
- Semiconductors
- Hardware
- Accelerator
- RISC-V
- Artificial Intelligence
website: https://www.nextsilicon.com/
---
