---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Hevo Agentic Access
  operation_count: 92
  slug: hevo-agentic-access
  summary_line: 92 operations · 55 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Destinations API from Hevo, for destinations.
  name: Hevo Destinations API
  slug: hevo-destinations-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Event Types API from Hevo, for event types.
  name: Hevo Event Types API
  slug: hevo-event-types-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Metadata API from Hevo, for metadata.
  name: Hevo Metadata API
  slug: hevo-metadata-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Models API from Hevo, for models.
  name: Hevo Models API
  slug: hevo-models-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The OAuth Accounts API from Hevo, for oauth accounts.
  name: Hevo OAuth Accounts API
  slug: hevo-oauth-accounts-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Objects API from Hevo, for objects.
  name: Hevo Objects API
  slug: hevo-objects-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Pipeline Jobs API from Hevo, for pipeline jobs.
  name: Hevo Pipeline Jobs API
  slug: hevo-pipeline-jobs-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Pipeline Objects API from Hevo, for pipeline objects.
  name: Hevo Pipeline Objects API
  slug: hevo-pipeline-objects-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Pipelines API from Hevo, for pipelines.
  name: Hevo Pipelines API
  slug: hevo-pipelines-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Schema Mappings API from Hevo, for schema mappings.
  name: Hevo Schema Mappings API
  slug: hevo-schema-mappings-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Transformations API from Hevo, for transformations.
  name: Hevo Transformations API
  slug: hevo-transformations-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Users API from Hevo, for users.
  name: Hevo Users API
  slug: hevo-users-api
- baseURL: https://us.hevodata.com
  baseurl_source: declared
  description: The Workflows API from Hevo, for workflows.
  name: Hevo Workflows API
  slug: hevo-workflows-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/hevo/capabilities/hevo-capability-edges.yml
  title: Hevo Business Capability Map
  type: CapabilityMap
  url: capabilities/hevo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hevo/agentic-access/hevo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hevo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hevo/rate-limits/hevo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hevo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hevo/plans/hevo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hevo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hevo/rules/hevo-rules.yml
  title: ''
  type: Spectral
  url: rules/hevo-rules.yml
- group: design
  href: https://artifacts.apis.io/hevo/json-ld/hevo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hevo-context.jsonld
- group: design
  href: https://artifacts.apis.io/hevo/vocabulary/hevo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hevo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hevo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hevo/data-model/hevo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hevo-data-model.yml
- group: design
  href: https://artifacts.apis.io/hevo/conventions/hevo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hevo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hevodata.com/
- group: auth
  href: https://artifacts.apis.io/hevo/authentication/hevo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hevo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hevo/errors/hevo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hevo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hevo/conformance/hevo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hevo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hevo/llms/hevo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hevo-llms.txt
- group: auth
  href: https://artifacts.apis.io/hevo/well-known/hevo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hevo-security.txt
- group: agent
  href: https://artifacts.apis.io/hevo/well-known/hevo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hevo-well-known.yml
- group: other
  href: https://artifacts.apis.io/hevo/hosts/hevo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hevo-hosts.yml
- group: other
  href: https://artifacts.apis.io/hevo/vendors/hevo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hevo-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://hevodata.com/integrations/source/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hevodata.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hevodata.com/
- group: auth
  title: ''
  type: Security
  url: https://hevodata.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hevodata.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hevodata.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://hevodata.com/login/
- group: company
  title: ''
  type: Blog
  url: https://hevodata.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.hevodata.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hevodata.com/edge/pipelines/working-with-pipelines/orchestrating-pipelines-with-external-tools/integrating-hevo-with-airflow/using-edge-pipelines-with-airflow/hevo-airflow-provider-setup/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.hevodata.com/
- group: auth
  href: https://artifacts.apis.io/hevo/security/hevo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hevo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hevo/security/hevo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hevo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hevo/security/hevo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hevo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hevodata.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hevodata.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-03'
  detail: The main website loads via JavaScript and provides no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://hevo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Hevo Data provides an automated unified data platform that enables businesses to extract, transform, and load data from over 210 sources into data warehouses, databases, and analytics tools. The service offers a no‑code ETL solution, real‑time data pipelines, and built‑in transformations, helping companies integrate and synchronize data across cloud and on‑premise environments without managing infrastructure.
image: https://res.cloudinary.com/hevo/image/upload/v1763645051/website-rewamp/meta-images/meta_zd2xrb.png
jsonld:
- class_count: 67
  name: Hevo Context
  property_count: 113
  slug: hevo-context
layout: provider
modified: '2026-12-03'
name: Hevo
nav: Providers
network: true
overview: 'Hevo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Destinations API, Event Types API, Metadata API, and 10 more. Tagged areas include Data Integration, ETL, Data Pipeline, Software-as-a-Service, and Automation.


  The Hevo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hevo''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 29 more developer resources.'
plans:
- name: Hevo Plans Pricing
  plan_count: 5
  slug: hevo-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Hevo Rate Limits
  slug: hevo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Hevo API Rules
  rule_count: 48
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 7
  slug: hevo-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 35.5
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hevo/hevo-2026-12-08T214459.png
security:
- kind: authentication
  name: Hevo Authentication
  slug: hevo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hevo Domain Security
  slug: hevo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hevo Vulnerability Disclosure
  slug: hevo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hevo Trust Center
  slug: hevo-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 2
skills:
- name: hevo-transformations-update-and-test
  slug: hevo-transformations-update-and-test
  url: https://artifacts.apis.io/hevo/skills/hevo-transformations-update-and-test.md
- name: hevo-workflow-run
  slug: hevo-workflow-run
  url: https://artifacts.apis.io/hevo/skills/hevo-workflow-run.md
slug: hevo
tags:
- Data Integration
- ETL
- Data Pipeline
- Software-as-a-Service
- Automation
website: https://hevodata.com/
---
