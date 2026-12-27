---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: derived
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for FairMind Brain services, providing AI model completions, embeddings, and other AI operations.
  name: FairMind Brain API
  slug: fairmind-brain-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/fairmind-ai/plans/fairmind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fairmind-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fairmind-ai/rules/fairmind-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fairmind-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fairmind-ai/json-ld/fairmind-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fairmind-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fairmind-ai/vocabulary/fairmind-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fairmind-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fairmind-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fairmind-ai/data-model/fairmind-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fairmind-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fairmind-ai/errors/fairmind-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairmind-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fairmind-ai/conformance/fairmind-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairmind-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/fairmind-ai/hosts/fairmind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairmind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairmind-ai/vendors/fairmind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairmind-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fairmind.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fairmind.ai/en/brain/quickstart
- group: auth
  href: https://artifacts.apis.io/fairmind-ai/security/fairmind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairmind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fairmind.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.fairmind.ai/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.fairmind.ai/en/support
- group: company
  title: ''
  type: About
  url: https://www.fairmind.ai/en/about
- group: company
  title: ''
  type: Careers
  url: https://www.fairmind.ai/en/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fairmind.ai/en/privacy
created: '2026-11-07'
description: FairMind provides a trust layer for AI agents in software development, linking requirements, decisions, issues, and documents to code with full history. Their platform enables agents to read context before acting, ensuring proposals are reviewed and confirmed by humans. Features include brain services for SDLC assessment, an academy, harness engineering resources, and quickstart guides, plus support and white papers. FairMind aims to make AI‑augmented development safe, auditable, and collaborative across the software lifecycle.
image: https://www.fairmind.ai/api/og?locale=en&path=&title=Trust+your+agents.&eyebrow=The+shared+memory+between+humans+and+AI+agents&subtitle=What+an+agent+writes+stays+a+proposal+until+a+person+confirms+it.
jsonld:
- class_count: 96
  name: Fairmind Ai Context
  property_count: 226
  slug: fairmind-ai-context
layout: provider
modified: '2026-11-07'
name: FairMind
nav: Providers
network: true
overview: 'FairMind publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, TrustLayer, Software Development, Collaboration, and Auditable.


  The FairMind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FairMind''s developer surface includes getting-started guide, engineering blog, support, and 16 more developer resources.'
plans:
- name: FairMind Plans Pricing
  plan_count: 3
  slug: fairmind-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: FairMind API Rules
  rule_count: 40
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 7
  slug: fairmind-ai-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 17.5
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FairMind Domain Security
  slug: fairmind-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: fairmind-ai-company-setup-and-dashboard
  slug: fairmind-ai-company-setup-and-dashboard
  url: https://artifacts.apis.io/fairmind-ai/skills/fairmind-ai-company-setup-and-dashboard.md
- name: fairmind-ai-create-and-list-plans
  slug: fairmind-ai-create-and-list-plans
  url: https://artifacts.apis.io/fairmind-ai/skills/fairmind-ai-create-and-list-plans.md
- name: fairmind-ai-create-model
  slug: fairmind-ai-create-model
  url: https://artifacts.apis.io/fairmind-ai/skills/fairmind-ai-create-model.md
- name: fairmind-ai-product-management
  slug: fairmind-ai-product-management
  url: https://artifacts.apis.io/fairmind-ai/skills/fairmind-ai-product-management.md
slug: fairmind-ai
tags:
- Artificial Intelligence
- TrustLayer
- Software Development
- Collaboration
- Auditable
website: https://www.fairmind.ai/en/
---
