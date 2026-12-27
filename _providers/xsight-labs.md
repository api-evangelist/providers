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
  href: https://artifacts.apis.io/xsight-labs/security/xsight-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xsight-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xsightlabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://xsightlabs.com/documentation
- group: operate
  title: ''
  type: Support
  url: https://xsightlabs.com/support
- group: company
  title: ''
  type: Blog
  url: https://xsightlabs.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xsightlabs.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xsightlabs.com/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xsightlabs
- group: agent
  href: https://artifacts.apis.io/xsight-labs/llms/xsight-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xsight-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/xsight-labs/terms/xsight-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xsight-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xsight-labs/privacy/xsight-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xsight-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xsight-labs/eligibility/xsight-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xsight-labs-eligibility.yml
created: '2026-07-17'
description: Xsight Labs is a fabless semiconductor company redefining AI and cloud connectivity with end-to-end, software-defined silicon for hyperscale data centers. Its X-Series programmable Ethernet switch silicon (X1, X2) delivers 3.2-12.8 Tbps with sub-700ns latency and is programmable through XISA, the first fully open, documented switch instruction set architecture, published under MPLv2. Its E-Series is billed as the industry's first fully software-defined 800G DPU family, placing 64 Arm Neoverse N2 cores directly in the data path and programmable with standard Linux tooling (XDP, DPDK, SPDK) with no proprietary SDK. Xsight Labs contributes SONiC platform code and a SAI implementation through its public GitHub organization. Backed by Battery Ventures among other investors. The company publishes technical documentation, XISA specifications, and programming examples rather than a hosted web API; no public OpenAPI, REST endpoints, or hosted API surface were found during enrichment.
image: https://avatars.githubusercontent.com/u/200502334?v=4
layout: provider
modified: '2026-07-21'
name: Xsight Labs
nav: Providers
network: true
overview: 'Xsight Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Networking, Data Center, and Switch Silicon.


  Xsight Labs'' developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xsight-labs/xsight-labs-2026-10-11T193813.png
security:
- kind: domain-security
  name: Xsight Labs Domain Security
  slug: xsight-labs-domain-security
  summary_line: TLSv1.3
slug: xsight-labs
tags:
- Company
- Semiconductors
- Networking
- Data Center
- Switch Silicon
- DPU
- AI Infrastructure
- SONiC
- Ethernet
- Hardware
website: https://xsightlabs.com
---
