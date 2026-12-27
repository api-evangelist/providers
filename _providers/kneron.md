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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kneron/security/kneron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kneron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kneron.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kneron.com/developer_center/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.kneron.com/docs/
- group: docs
  title: Kneron PLUS Python API document
  type: APIReference
  url: https://doc.kneron.com/docs/plus_python/api_document/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.kneron.com/docs/plus_c/getting_started/
- group: other
  title: ''
  type: Downloads
  url: https://www.kneron.com/support/developers/
- group: operate
  title: ''
  type: Support
  url: https://www.kneron.com/support/
- group: operate
  title: Kneron Developer Forums
  type: Community
  url: https://www.kneron.com/forum/
- group: operate
  title: ''
  type: FAQ
  url: https://www.kneron.com/support/developers/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.kneron.com/news/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kneron
- group: other
  title: ''
  type: DockerHub
  url: https://hub.docker.com/u/kneron
- group: start
  title: KNEO marketplace registration
  type: SignUp
  url: https://kneo.kneron.com/register
- group: start
  title: ''
  type: Login
  url: https://www.kneron.com/login/
- group: commercial
  title: KNEO terms of service
  type: TermsOfService
  url: https://kneo.kneron.com/conditions-of-use
- group: commercial
  title: KNEO privacy notice
  type: PrivacyPolicy
  url: https://kneo.kneron.com/privacy-notice
- group: operate
  title: ''
  type: Contact
  url: https://www.kneron.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.kneron.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.kneron.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/18611732/
- group: other
  title: KNEO AI app marketplace
  type: Marketplace
  url: https://kneo.kneron.com/
- group: other
  title: KneoEdge on-premise LLM appliances
  type: Product
  url: https://kneoedge.kneron.com/
- group: agent
  href: https://artifacts.apis.io/kneron/llms/kneron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kneron-llms.txt
- group: build
  href: https://artifacts.apis.io/kneron/packages/kneron-packages.yml
  title: ''
  type: Packages
  url: packages/kneron-packages.yml
- group: build
  href: https://artifacts.apis.io/kneron/packages/kneron-packages.yml
  title: ''
  type: SDKs
  url: packages/kneron-packages.yml
- group: design
  href: https://artifacts.apis.io/kneron/lifecycle/kneron-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kneron-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/kneron/cli/kneron-cli.yml
  title: ''
  type: CLI
  url: cli/kneron-cli.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/kneron_stock/
- group: commercial
  href: https://artifacts.apis.io/kneron/terms/kneron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kneron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kneron/privacy/kneron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kneron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kneron/eligibility/kneron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kneron-eligibility.yml
created: '2026-08-04'
description: 'Kneron is a full-stack edge AI company founded in October 2015 by Albert Liu and headquartered in San Diego, California, with operations in Taipei. It designs its own reconfigurable neural processing unit (NPU) architecture and ships it as edge AI system-on-chip silicon — the KL520, KL720, KL630, KL730, KL830 and KL1140 lines — together with the software needed to run models on that silicon: the Kneron PLUS (KP) inference SDK for C, C++ and Python, per-device firmware SDKs, and a model toolchain of ONNX converter, compiler, quantizer, evaluator and simulator distributed as the kneron/toolchain container. Products built on the stack include the KNEO Pi single-board computer and its developer community, the KNEO marketplace of edge AI applications, the KNEO 300/330 private edge GPT servers and the KneoEdge line of on-premise LLM and VLM appliances aimed at healthcare, finance and government buyers who need air-gapped inference. Kneron has raised roughly $190M from Horizons Ventures,
  Alibaba Entrepreneurs Fund, Qualcomm, Sequoia Capital, CDIB, Foxconn and Himax. Kneron publishes no public HTTP API: contract discovery across www.kneron.com, doc.kneron.com, kneo.kneron.com and kneoedge.kneron.com found no OpenAPI, Swagger, GraphQL, AsyncAPI, MCP or A2A surface, and no /.well-known/ documents. Its programmable surface is the on-device KP API plus toolchain CLIs, and its one machine-readable agent-facing artifact is a published llms.txt at kneoedge.kneron.com describing the on-premise LLM appliance line.'
image: https://www.kneron.com/image/cover.jpg
layout: provider
modified: '2026-08-04'
name: Kneron
nav: Providers
network: true
overview: 'Kneron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge AI, Semiconductors, and Neural Processing Unit.


  Kneron''s developer surface includes documentation, API reference, getting-started guide, support, FAQ, engineering blog, signup flow, and 25 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 25.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kneron/kneron-2026-08-07T171256.png
security:
- kind: domain-security
  name: Kneron Domain Security
  slug: kneron-domain-security
  summary_line: TLSv1.2 · DMARC
slug: kneron
tags:
- Company
- Artificial Intelligence
- Edge AI
- Semiconductors
- Neural Processing Unit
- Machine Learning
- Computer Vision
- AIoT
- Hardware
- LLM
- On-Premise AI
- SDK
- Embedded Systems
website: https://www.kneron.com/
---
