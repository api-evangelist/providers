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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: JD Cloud OpenAPI is the programmatic control plane for JD Technology's public cloud — compute (VM), storage, databases (RDS), networking, containers, CDN, AI and security services. Each product expose
  name: JD Cloud OpenAPI
  slug: jd-cloud-openapi
artifact_total: 3
common:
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
- group: agent
  href: https://artifacts.apis.io/jd-technology/llms/jd-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jd-technology-llms.txt
created: '2026-07-17'
description: JD Technology Group (京东科技集团) is the technology and cloud subsidiary of JD.com, delivering digital-transformation services to government, financial institutions, and enterprises. Its primary developer surface is JD Cloud (京东云), a full-stack public cloud offering compute, storage, databases, networking, AI, security, and industry solutions exposed through the JD Cloud OpenAPI. Developers integrate via signed (access-key / secret-key) OpenAPI calls to per-service endpoints, and JD Technology publishes first-party SDKs for Java, Go, Python, PHP, .NET, Node.js and iOS plus a cross-platform command line (jdc) on GitHub. This profile was surfaced as a portfolio company of HSG and enriched from JD Technology's public developer surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jd-technology.png
layout: provider
modified: '2026-10-06'
name: JD Technology
nav: Providers
network: true
overview: 'JD Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Cloud, Cloud Computing, and Infrastructure.


  JD Technology''s developer surface includes engineering blog, documentation, API reference, signup flow, CLI, authentication, and 7 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 28.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
