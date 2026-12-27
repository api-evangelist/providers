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
  - '{''url'': ''https://www.forestadmin.com'', ''status'': 301, ''note'': ''declared website redirects to https://forest.app/ — a different registrable domain (forestadmin.com -> forest.app), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Forest Admin Admin Backend is a REST API deployed on the customer's own infrastructure. It translates UI calls from the Forest Admin browser interface into database queries covering CRUD operation
  name: Forest Admin REST API (Admin Backend)
  slug: admin-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/forestadmin/security/forestadmin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forestadmin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forestadmin.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.forestadmin.com/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ForestAdmin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forestadmin
- group: company
  title: ''
  type: Blog
  url: https://www.forestadmin.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.forestadmin.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forestadmin.com
- group: operate
  title: ''
  type: Community
  url: https://community.forestadmin.com
- group: commercial
  href: https://artifacts.apis.io/forestadmin/plans/forestadmin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forestadmin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/forestadmin/rate-limits/forestadmin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forestadmin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forestadmin/finops/forestadmin-finops.yml
  title: ''
  type: FinOps
  url: finops/forestadmin-finops.yml
- group: design
  href: https://artifacts.apis.io/forestadmin/vocabulary/forestadmin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forestadmin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forestadmin/json-ld/forestadmin-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/forestadmin-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/forestadmin/ai-marketplace
created: 2026-06-12
description: Forest Admin is an ops orchestration platform and internal tool builder that enables operations and compliance teams to manage data, workflows, and business processes through a customizable admin panel. It uses an agent-based architecture where developers deploy a REST API agent (Admin Backend) on their own infrastructure, keeping data entirely within client-controlled servers. The platform supports Node.js, Ruby on Rails, Python (Django/Flask), and PHP (Laravel/Symfony) agents that introspect data models and expose CRUD, filtering, pagination, and sorting capabilities through a generated Admin API. Forest Admin includes role-based access control (RBAC), JWT-based dual authentication, AI-assisted workflows, MCP server integration, SOC 2 compliance, and human-AI collaboration features for regulated industries such as fintech, KYC/AML, and payments operations.
finops:
- has_sources: false
  method: generated
  name: Forest Admin Finops
  primary_unit: ''
  service_category: ''
  slug: forestadmin-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forestadmin.png
jsonld:
- class_count: 12
  name: Forestadmin Context
  property_count: 20
  slug: forestadmin-context
layout: provider
modified: '2026-06-12'
name: Forest Admin
nav: Providers
network: true
overview: 'Forest Admin is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API (Admin Backend). Tagged areas include Admin Panel, Internal Tools, RBAC, Workflow Automation, and CRUD.


  The Forest Admin catalog on APIs.io includes 1 JSON-LD context.


  Forest Admin''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Forest Admin Plans Pricing
  plan_count: 3
  slug: forestadmin-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Forest Admin Rate Limits
  slug: forestadmin-rate-limits
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 13.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 27.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forestadmin/forestadmin-2026-06-20T181423.png
security:
- kind: domain-security
  name: Forest Admin Domain Security
  slug: forestadmin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forestadmin
tags:
- Admin Panel
- Internal Tools
- RBAC
- Workflow Automation
- CRUD
- Fintech
- Compliance
- Low-Code
- AI Agents
website: https://www.forestadmin.com
---
