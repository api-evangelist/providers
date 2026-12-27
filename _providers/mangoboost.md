---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 9.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'LLMBoost is MangoBoost''s enterprise LLM inference server. It serves the OpenAI REST API on /v1 so an existing OpenAI client migrates with a base-URL change: POST /v1/chat/completions, POST /v1/complet'
  name: Mango LLMBoost Inference Server API
  slug: llmboost-inference
- description: The Mango SDK development package (libmango-dev) provides the C/C++ user API, libraries and example applications for programming MangoBoost DPU devices. Documented API groups are Common, Device Contex
  name: Mango SDK Device API (libmango)
  slug: mango-sdk
- description: MangoBoost ships an Open Programmable Infrastructure (OPI) gRPC bridge that translates standard OPI storage API calls into MangoBoost SDK / SPDK RPC calls on the DPU, so NVMe-oF initiator (NTI) and ta
  name: Mango OPI Storage Bridge gRPC API
  slug: opi-storage-bridge
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opiproject/opi-mangoboost-bridge/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opiproject/opi-mangoboost-bridge/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/opiproject/opi-mangoboost-bridge/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/mangoboost/security/mangoboost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangoboost-domain-security.yml
- group: build
  href: https://artifacts.apis.io/mangoboost/packages/mangoboost-packages.yml
  title: ''
  type: Packages
  url: packages/mangoboost-packages.yml
- group: build
  href: https://artifacts.apis.io/mangoboost/packages/mangoboost-packages.yml
  title: ''
  type: SDKs
  url: packages/mangoboost-packages.yml
- group: build
  href: https://artifacts.apis.io/mangoboost/cli/mangoboost-cli.yml
  title: ''
  type: CLI
  url: cli/mangoboost-cli.yml
- group: auth
  href: https://artifacts.apis.io/mangoboost/authentication/mangoboost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mangoboost-authentication.yml
- group: design
  href: https://artifacts.apis.io/mangoboost/conventions/mangoboost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mangoboost-conventions.yml
- group: design
  href: https://artifacts.apis.io/mangoboost/errors/mangoboost-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mangoboost-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mangoboost/lifecycle/mangoboost-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mangoboost-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mangoboost/conformance/mangoboost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mangoboost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mangoboost/llms/mangoboost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mangoboost-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.mangoboost.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sdk.mangoboost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://llmboost.mangoboost.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sdk.mangoboost.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://llmboost.mangoboost.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.mangoboost.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.mangoboost.io/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MangoBoost
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mangoboost.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mangoboost.io/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.mangoboost.io/careers
- group: company
  title: ''
  type: News
  url: https://www.mangoboost.io/media/news
- group: other
  title: ''
  type: Publications
  url: https://www.mangoboost.io/resources/publications
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mangoboost/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/mangoboost_inc
- group: commercial
  href: https://artifacts.apis.io/mangoboost/terms/mangoboost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mangoboost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mangoboost/privacy/mangoboost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mangoboost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mangoboost/eligibility/mangoboost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mangoboost-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mangoboost/ai-preferences/mangoboost-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mangoboost-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mangoboost/data-license/mangoboost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mangoboost-data-license.yml
created: '2026-08-04'
description: 'MangoBoost, Inc. builds full-stack Data Processing Unit (DPU) hardware and AI-infrastructure software for data centers. Founded in 2022 and headquartered in Seattle with operations in Canada and Korea, the company ships the Mango BoostX DPU family (RoCE AI / RDMA, NVMe-oF initiator and target, TCP Offload Engine), the Mango SDK — a C/C++ device library (libmango), CLI tools (mango-ctl, mango-smi) and an OPI-compliant gRPC storage bridge — and Mango LLMBoost, an enterprise LLM inference server that exposes a drop-in OpenAI-compatible REST API on customer-owned AMD Instinct GPUs. Its developer surface is self-hosted rather than SaaS: the LLMBoost server is distributed as a container plus the llmboost_hub (lbh) Python CLI, and the DPU is programmed through libmango and OPI gRPC on the card.'
image: https://cdn.sanity.io/images/hx87iaks/production/044e3e87d4c32dc3c01996e772f4b3f7c08b873e-376x61.png
layout: provider
modified: '2026-08-04'
name: MangoBoost
nav: Providers
network: true
overview: 'MangoBoost is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Infrastructure, and Data Center.


  MangoBoost''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: base
      contribution: -3.26
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 29.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mangoboost/mangoboost-2026-08-07T171949.png
security:
- kind: authentication
  name: MangoBoost Authentication
  slug: mangoboost-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: MangoBoost Domain Security
  slug: mangoboost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mangoboost
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Infrastructure
- Data Center
- Semiconductors
- Hardware
- Storage
- Networking
- Inference
- GPU
- DPU
website: https://www.mangoboost.io/
---
