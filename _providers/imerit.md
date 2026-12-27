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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for iMerit services as described in the Guides section.
  name: iMerit API
  slug: imerit-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/imerit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/imerit/hosts/imerit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imerit-hosts.yml
- group: other
  href: https://artifacts.apis.io/imerit/vendors/imerit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imerit-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imerit.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://imerit.ai/resources/news/
- group: docs
  title: ''
  type: Documentation
  url: https://imerit.ai/resources/guides/
- group: company
  title: ''
  type: Blog
  url: https://imerit.ai/resources/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.imerit.net/
- group: auth
  href: https://artifacts.apis.io/imerit/security/imerit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imerit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imerit.ai/
coverage:
  checked: '2026-12-04'
  detail: Documentation is served as a JavaScript‑rendered site with no publicly available OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.imerit.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: iMerit provides AI data annotation, model fine‑tuning, and evaluation services. The company offers a broad portfolio of annotation tools for images, video, text, audio, and 3D point clouds, serving sectors such as computer vision, medical imaging, autonomous vehicles, and natural language processing. iMerit emphasizes secure, compliant data handling, holding SOC 2, ISO 27001, GDPR, HIPAA, and TISAX certifications, and supports advanced AI workflows including generative AI evaluation, reinforcement learning from human feedback, and red‑team testing of agentic models.
image: https://imerit.ai/wp-content/uploads/2025/08/iMerit-1.jpg
layout: provider
modified: '2026-12-04'
name: iMerit
nav: Providers
network: true
overview: 'iMerit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Annotation, Machine Learning, Computer Vision, and Healthcare.


  iMerit''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imerit/imerit-2026-12-08T220115.png
security:
- kind: domain-security
  name: iMerit Domain Security
  slug: imerit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: imerit
tags:
- Artificial Intelligence
- Data Annotation
- Machine Learning
- Computer Vision
- Healthcare
website: https://imerit.ai/
---
