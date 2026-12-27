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
  type: Website
  url: https://amperecomputing.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://amperecomputing.com/developers
- group: operate
  title: ''
  type: Support
  url: https://amperecomputing.com/company/support-center
- group: operate
  title: ''
  type: Community
  url: https://community.amperecomputing.com/
- group: company
  title: ''
  type: Blog
  url: https://amperecomputing.com/blogs/category/all/1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmpereComputing
- group: auth
  title: ''
  type: Security
  url: https://amperecomputing.com/products/product-security
- group: auth
  href: https://artifacts.apis.io/ampere-computing/security/ampere-computing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ampere-computing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ampere-computing/security/ampere-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampere-computing-domain-security.yml
- group: build
  href: https://artifacts.apis.io/ampere-computing/packages/ampere-computing-packages.yml
  title: ''
  type: Packages
  url: packages/ampere-computing-packages.yml
- group: agent
  href: https://artifacts.apis.io/ampere-computing/llms/ampere-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ampere-computing-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amperecomputing.com/home/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://amperecomputing.com/auth/register
- group: start
  title: ''
  type: Login
  url: https://amperecomputing.com/auth/login
- group: company
  title: ''
  type: Newsroom
  url: https://amperecomputing.com/company/newsroom
- group: company
  title: ''
  type: Newsletter
  url: https://amperecomputing.com/newsletter
- group: other
  href: https://artifacts.apis.io/ampere-computing/privacy/ampere-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ampere-computing-privacy-policy.yml
coverage:
  checked: '2026-08-06'
  detail: Ampere runs an Azure API Management gateway at api.amperecomputing.com, but its developer portal publicly lists only Azure's stock sample "Echo API" and the default Starter/Unlimited products — there is no Ampere API on it, and the Developer Center at /developers is a hardware porting, tooling and benchmarking programme with no API reference, spec, SDK or key issuance anywhere in the 1,075-URL sitemap.
  evidence:
  - status: 200
    url: https://apim-ampere-prod.developer.azure-api.net/developer/apis?api-version=2022-04-01-preview
  - status: 404
    url: https://api.amperecomputing.com/openapi.json
  - status: 404
    url: https://amperecomputing.com/openapi.json
  - status: 404
    url: https://amperecomputing.com/.well-known/agent-card.json
  - status: 404
    url: https://amperecomputing.com/llms.txt
  - status: 200
    url: https://amperecomputing.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Ampere Computing is a Santa Clara, California semiconductor company founded in 2018 by Renee James and now part of the SoftBank Group. It designs Arm-based Cloud Native Processors — the Ampere Altra and Altra Max families (up to 128 cores) and the flagship AmpereOne family (up to 192 single-threaded cores) — for cloud, AI inference and edge deployments. Alongside the silicon it ships a software stack: Ampere Optimized AI frameworks (PyTorch, TensorFlow, ONNX Runtime, llama.cpp, Ollama) distributed as first-party container images, tuned GCC/glibc/binutils builds, performance and porting tooling, and an arm64 developer community. Ampere publishes no public developer API — its developer program is a hardware, tooling and porting program rather than an API program.'
image: https://uawartifacts.blob.core.windows.net/upload-files/Ampere_Chip_Primary_Share_Image_fd401877af.jpg
layout: provider
modified: '2026-08-06'
name: Ampere Computing
nav: Providers
network: true
overview: 'Ampere Computing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Processors, Cloud Infrastructure, and Arm64.


  Ampere Computing''s developer surface includes support, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ampere-computing/ampere-computing-2026-08-07T161339.png
security:
- kind: domain-security
  name: Ampere Computing Domain Security
  slug: ampere-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ampere Computing Vulnerability Disclosure
  slug: ampere-computing-vulnerability-disclosure
  summary_line: Hackerone
slug: ampere-computing
tags:
- Company
- Semiconductors
- Processors
- Cloud Infrastructure
- Arm64
- Inference
- Edge Computing
- Compute Hardware
- Open Source
website: https://amperecomputing.com/
---
