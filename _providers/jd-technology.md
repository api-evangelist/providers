---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JD Cloud OpenAPI is the programmatic control plane for JD Technology's public cloud — compute (VM), storage, databases (RDS), networking, containers, CDN, AI and security services. Each product expose
  name: JD Cloud OpenAPI
  slug: jd-cloud-openapi
- description: JD Technology API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: JD Technology API
  slug: jd-technology-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/jd-technology/capabilities/jd-technology-capability-edges.yml
  title: JD Technology Business Capability Map
  type: CapabilityMap
  url: capabilities/jd-technology-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/jd-technology/rules/jd-technology-rules.yml
  title: ''
  type: Spectral
  url: rules/jd-technology-rules.yml
- group: design
  href: https://artifacts.apis.io/jd-technology/vocabulary/jd-technology-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jd-technology-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jd-technology/conformance/jd-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jd-technology-conformance.yml
- group: other
  href: https://artifacts.apis.io/jd-technology/hosts/jd-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jd-technology-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.jdt.com.cn/news/list
- group: company
  title: ''
  type: Blog
  url: https://www.jdt.com.cn/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.jdcloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jdcloud.com/cn/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jdcloud.com/cn/common-declaration/api/introduction
- group: company
  title: ''
  type: Website
  url: https://www.jdt.com.cn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jdcloud-api
- group: start
  title: ''
  type: SignUp
  url: https://login.jdcloud.com/
- group: build
  href: https://artifacts.apis.io/jd-technology/packages/jd-technology-packages.yml
  title: ''
  type: Packages
  url: packages/jd-technology-packages.yml
- group: build
  href: https://artifacts.apis.io/jd-technology/packages/jd-technology-packages.yml
  title: ''
  type: SDKs
  url: packages/jd-technology-packages.yml
- group: build
  href: https://artifacts.apis.io/jd-technology/cli/jd-technology-cli.yml
  title: ''
  type: CLI
  url: cli/jd-technology-cli.yml
- group: auth
  href: https://artifacts.apis.io/jd-technology/authentication/jd-technology-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jd-technology-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jd-technology/security/jd-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jd-technology-domain-security.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known endpoints; only HTML documentation is available.
  evidence:
  - status: 401
    url: https://api.jdcloud-api.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: JD Technology Group (京东科技集团) is the technology and cloud subsidiary of JD.com, delivering digital-transformation services to government, financial institutions, and enterprises. Its primary developer surface is JD Cloud (京东云), a full-stack public cloud offering compute, storage, databases, networking, AI, security, and industry solutions exposed through the JD Cloud OpenAPI. Developers integrate via signed (access-key / secret-key) OpenAPI calls to per-service endpoints, and JD Technology publishes first-party SDKs for Java, Go, Python, PHP, .NET, Node.js and iOS plus a cross-platform command line (jdc) on GitHub. This profile was surfaced as a portfolio company of HSG and enriched from JD Technology's public developer surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jd-technology.png
layout: provider
modified: '2026-10-06'
name: JD Technology
nav: Providers
network: true
overview: 'JD Technology is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Cloud, Cloud Computing, and Infrastructure.


  The JD Technology catalog on APIs.io includes 1 Spectral governance ruleset.


  JD Technology''s developer surface includes engineering blog, documentation, API reference, signup flow, CLI, authentication, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: JD Technology API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: jd-technology-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 21.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
screenshot: https://apis.io/screenshots/jd-technology/jd-technology-2026-07-25T223219.png
security:
- kind: authentication
  name: JD Technology Authentication
  slug: jd-technology-authentication
  summary_line: requestSignature · 2 schemes
- kind: domain-security
  name: JD Technology Domain Security
  slug: jd-technology-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jd-technology
tags:
- Company
- Technology
- Cloud
- Cloud Computing
- Infrastructure
- Fintech
- Artificial Intelligence
- Developer Platform
- OpenAPI
- China
website: https://www.jdt.com.cn/
---
