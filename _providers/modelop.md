---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST-compliant, microservices-based API of ModelOp Center. It exposes the governance inventory (StoredModel entities — Use Cases and Model Implementations), snapshots (immutable model versions), a
  name: ModelOp Center REST API
  slug: modelop-center-rest-api
artifact_total: 6
asyncapis:
- description: ''
  name: Modelop Runtime Streams
  slug: modelop-runtime-streams
common:
- group: auth
  href: https://artifacts.apis.io/modelop/security/modelop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modelop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.modelop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://modelopdocs.atlassian.net/wiki/spaces/MDHV
- group: start
  title: ''
  type: GettingStarted
  url: https://modelopdocs.atlassian.net/wiki/spaces/MDHV/pages/3159982123/Getting+Started+with+ModelOp+Center
- group: operate
  title: ''
  type: Support
  url: https://www.modelop.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.modelop.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modelop
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modelop.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/modelop/llms/modelop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modelop-llms.txt
- group: build
  href: https://artifacts.apis.io/modelop/packages/modelop-packages.yml
  title: ''
  type: Packages
  url: packages/modelop-packages.yml
- group: build
  href: https://artifacts.apis.io/modelop/cli/modelop-cli.yml
  title: ''
  type: CLI
  url: cli/modelop-cli.yml
- group: auth
  href: https://artifacts.apis.io/modelop/authentication/modelop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modelop-authentication.yml
- group: design
  href: https://artifacts.apis.io/modelop/conventions/modelop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modelop-conventions.yml
- group: design
  href: https://artifacts.apis.io/modelop/conformance/modelop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modelop-conformance.yml
- group: operate
  href: https://artifacts.apis.io/modelop/changelog/modelop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modelop-changelog.yml
- group: design
  href: https://artifacts.apis.io/modelop/lifecycle/modelop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modelop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/modelop/data-model/modelop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modelop-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/modelop/plans/modelop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modelop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/modelop/rate-limits/modelop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modelop-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/modelop/privacy/modelop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modelop-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/modelop/LLMSupportChatbot
created: '2026-08-25'
description: ModelOp is enterprise software for governing and operationalizing artificial intelligence at scale. Founded as Open Data Group and headquartered in Chicago, Illinois, it sells an "AI system of record" — the Enterprise AI Command Center, powered by the ModelOp AI Delivery Engine (MADE) and delivered as ModelOp Center — that lets large regulated organizations inventory every AI asset, automate the model lifecycle from intake through retirement, enforce governance and regulatory policy, and report on cost, risk and ROI across traditional machine learning, generative AI and agentic AI. The platform is customer-deployed (Helm chart on Kubernetes) with a REST-compliant microservices architecture, a `moc` CLI, OAuth 2.0/OIDC authentication against the enterprise's own identity provider, and 50+ integrations spanning cloud, AI/ML platforms, data, BI, GRC, ITSM and security systems. Because ModelOp Center runs inside the customer's own infrastructure, its Swagger UI and OpenAPI document
  are served only from a customer instance and are not published at any public URL.
image: https://cdn.prod.website-files.com/66205eb2534d2143f98716a4/6a1e0cff57f08839578807be_Homepage%20Image%20for%20Website%20Metadata%20-%201200x630%20v2.png
layout: provider
modified: '2026-08-25'
name: ModelOp
nav: Providers
network: true
overview: 'ModelOp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Governance, Model Risk Management, Machine Learning, MLOps, and ModelOps.


  The ModelOp catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ModelOp''s developer surface includes documentation, getting-started guide, support, engineering blog, CLI, authentication, changelog, and 14 more developer resources.'
plans:
- name: ModelOp Plans Pricing
  plan_count: 0
  slug: modelop-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: ModelOp Rate Limits
  slug: modelop-rate-limits
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 35.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modelop/modelop-2026-09-02T150603.png
security:
- kind: authentication
  name: ModelOp Authentication
  slug: modelop-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ModelOp Domain Security
  slug: modelop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modelop
tags:
- AI Governance
- Model Risk Management
- Machine Learning
- MLOps
- ModelOps
- AI Lifecycle Automation
- Enterprise Software
- Compliance
- Model Monitoring
- Governance Risk and Compliance
- Artificial Intelligence
website: https://www.modelop.com/
---
