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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Single GraphQL API for the Edvisor.io education-recruitment platform, covering students, quotes, school offerings, enrollments, invoices, and agency/school company management. Bearer API-key authentic
  name: Edvisor.io GraphQL API
  slug: edvisorio-graphql-api
artifact_total: 8
asyncapis:
- description: ''
  name: Edvisorio Webhooks
  slug: edvisorio-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/edvisorio/plans/edvisorio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edvisorio-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/edvisorio/security/edvisorio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edvisorio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edvisor.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.edvisor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edvisor.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.edvisor.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.edvisor.io/
- group: docs
  href: https://artifacts.apis.io/edvisorio/graphql/edvisorio-api-v2-graphql.graphql
  title: ''
  type: GraphQL
  url: graphql/edvisorio-api-v2-graphql.graphql
- group: design
  href: https://artifacts.apis.io/edvisorio/asyncapi/edvisorio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edvisorio-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/edvisorio/authentication/edvisorio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edvisorio-authentication.yml
- group: design
  href: https://artifacts.apis.io/edvisorio/conventions/edvisorio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edvisorio-conventions.yml
- group: design
  href: https://artifacts.apis.io/edvisorio/errors/edvisorio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edvisorio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edvisorio/data-model/edvisorio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edvisorio-data-model.yml
- group: build
  href: https://artifacts.apis.io/edvisorio/packages/edvisorio-packages.yml
  title: ''
  type: Packages
  url: packages/edvisorio-packages.yml
- group: design
  href: https://artifacts.apis.io/edvisorio/components/edvisorio-components.yml
  title: ''
  type: Components
  url: components/edvisorio-components.yml
- group: agent
  href: https://artifacts.apis.io/edvisorio/mcp/edvisorio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/edvisorio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/edvisorio/llms/edvisorio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edvisorio-llms.txt
- group: design
  href: https://artifacts.apis.io/edvisorio/lifecycle/edvisorio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edvisorio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/edvisorio/conformance/edvisorio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edvisorio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://edvisor.io/privacy
- group: start
  href: https://artifacts.apis.io/edvisorio/sandbox/edvisorio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/edvisorio-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/edvisorio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edvisor-io
- group: company
  title: ''
  type: Blog
  url: https://blog.edvisor.io
- group: commercial
  title: ''
  type: Pricing
  url: https://edvisor.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://edvisor.io/pricing#agencies
- group: start
  title: ''
  type: Login
  url: https://app.edvisor.io
- group: operate
  title: ''
  type: Support
  url: mailto:support@edvisor.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edvisor.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edvisor.io/privacy
- group: commercial
  href: https://artifacts.apis.io/edvisorio/terms/edvisorio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edvisorio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edvisorio/privacy/edvisorio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edvisorio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edvisorio/compliance/edvisorio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/edvisorio-compliance.yml
- group: other
  href: https://artifacts.apis.io/edvisorio/eligibility/edvisorio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edvisorio-eligibility.yml
created: '2026-07-17'
description: Edvisor.io is a B2B international-education recruitment platform that connects education agencies with 700+ partner schools across 80+ countries. Agencies browse school portfolios with live pricing, build and send student quotes, manage the student journey from inquiry through enrollment, and track commissions and invoices; schools distribute programs to 5,000+ active agencies, grow and manage their agency network, and analyze their enrollment pipeline. The platform has processed over $2B in tuition. Edvisor exposes a GraphQL API at api-v2.edvisor.io/graphql (226 queries, 203 mutations, Bearer API-key auth) plus webhooks for two-way synchronization with external CRM and back-office systems.
finops:
- has_sources: true
  method: derived
  name: Edvisor.io Finops
  primary_unit: campus
  service_category: ''
  slug: edvisorio-finops
  template: false
image: https://www.edvisor.io/images/og-image.png
layout: provider
modified: '2026-07-19'
name: Edvisor.io
nav: Providers
network: true
overview: 'Edvisor.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Student Recruitment, International Education, and EdTech.


  The Edvisor.io catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Edvisor.io''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Edvisor.io Plans Pricing
  plan_count: 4
  slug: edvisorio-plans-pricing
random_paper: 20
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 18.4
      score: 23.3
      weight: 0.15
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 4.5
    contract_quality: 46.9
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 52.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edvisorio/edvisorio-2026-07-25T212910.png
security:
- kind: authentication
  name: Edvisor.io Authentication
  slug: edvisorio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Edvisor.io Domain Security
  slug: edvisorio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Create a student and build a quote (Edvisor.io)
  slug: edvisorio-create-and-quote-student
  url: https://artifacts.apis.io/edvisorio/skills/edvisorio-create-and-quote-student.md
- name: Keep an external CRM in sync with Edvisor.io (webhooks + polling)
  slug: edvisorio-sync-via-webhooks
  url: https://artifacts.apis.io/edvisorio/skills/edvisorio-sync-via-webhooks.md
slug: edvisorio
tags:
- Company
- Education
- Student Recruitment
- International Education
- EdTech
- GraphQL
- Marketplace
- Webhook
website: https://edvisor.io/
---
