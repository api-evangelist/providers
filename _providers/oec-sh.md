---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Platform for deploying Odoo Community Edition
  name: OEC.sh API
  slug: oecsh-api
- description: Platform for deploying Odoo Community Edition
  name: OEC.sh Api API
  slug: oec-sh-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/oec-sh/plans/oec-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oec-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/rules/oec-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/oec-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/json-ld/oec-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oec-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/oec-sh/vocabulary/oec-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oec-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/data-model/oec-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oec-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/conventions/oec-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oec-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/conventions/oec-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oec-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/errors/oec-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oec-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oec-sh/conformance/oec-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oec-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oec-sh/llms/oec-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oec-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/oec-sh/hosts/oec-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oec-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/oec-sh/vendors/oec-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oec-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oec.sh/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://oec.sh/help
- group: auth
  title: ''
  type: Security
  url: https://oec.sh/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oec.sh/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://oec.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://platform.oec.sh/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OCA
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oec.sh/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://oec.sh/changelog
- group: company
  title: ''
  type: Blog
  url: https://oec.sh/blog
- group: docs
  title: ''
  type: APIReference
  url: https://doc.oec.sh/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.oec.sh/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://doc.oec.sh/
- group: auth
  href: https://artifacts.apis.io/oec-sh/security/oec-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oec-sh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oec-sh/security/oec-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oec-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oec.sh/
created: '2026-11-19'
description: OpenEduCat Inc. provides free and managed Odoo hosting on any cloud, offering significant cost savings compared to Odoo.sh. The platform supports multi‑tenant SaaS architecture, automated server management, and a control panel for developers and resellers. It includes tools for migration, Docker‑compose generation, and AI‑assisted development, with extensive documentation, pricing calculators, and compliance resources across 179 countries.
image: https://oec.sh/og-image.png
json_schemas:
- name: MigrationResponse
  property_count: 53
  slug: oec-sh-migration-response
- name: ProjectEnvironmentCreate
  property_count: 33
  slug: oec-sh-project-environment-create
- name: ProjectEnvironmentResponse
  property_count: 70
  slug: oec-sh-project-environment-response
- name: TaskResponse
  property_count: 33
  slug: oec-sh-task-response
- name: VMCreate
  property_count: 30
  slug: oec-sh-vmcreate
- name: VMResponse
  property_count: 80
  slug: oec-sh-vmresponse
jsonld:
- class_count: 120
  name: Oec Sh Context
  property_count: 402
  slug: oec-sh-context
layout: provider
modified: '2026-11-19'
name: OpenEduCat Inc.
nav: Providers
network: true
overview: 'OpenEduCat Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including OEC.sh Api API, and 1 more. Tagged areas include Odoo, Hosting, Software-as-a-Service, Cloud, and Open Source.


  The OpenEduCat Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenEduCat Inc.''s developer surface includes support, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: OpenEduCat Inc. Plans Pricing
  plan_count: 4
  slug: oec-sh-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: OpenEduCat Inc. API Rules
  rule_count: 50
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 17
  slug: oec-sh-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: domain-security
  name: OpenEduCat Inc. Domain Security
  slug: oec-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenEduCat Inc. Trust Center
  slug: oec-sh-trust-center
  summary_line: trust center published
slug: oec-sh
tags:
- Odoo
- Hosting
- Software-as-a-Service
- Cloud
- Open Source
website: https://oec.sh/
---
