---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GraphQL API behind the Adventus.io recruiter and student applications. Exposes 47 queries and 30 mutations across students, student documents, academic achievements, notes, activities, messaging t
  name: Adventus.io GraphQL API
  slug: adventusio-graphql
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://adventus.io/
- group: start
  title: ''
  type: Login
  url: https://app.adventus.io/admin/login
- group: start
  title: ''
  type: SignUp
  url: https://signup.adventus.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://adventus.io/pricing-recruiters-new/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adventus.io/website-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adventus.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://adventus.io/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://blog.adventus.io/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.adventus.io/rss.xml
- group: company
  title: ''
  type: About
  url: https://adventus.io/company/
- group: company
  title: ''
  type: Careers
  url: https://adventus.io/careers/
- group: auth
  title: ''
  type: Compliance
  url: https://adventus.io/recruiters/security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adventusio
- group: commercial
  href: https://artifacts.apis.io/adventusio/plans/adventusio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adventusio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adventusio/rate-limits/adventusio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adventusio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/adventusio/lifecycle/adventusio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adventusio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adventusio/conformance/adventusio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adventusio-conformance.yml
- group: build
  href: https://artifacts.apis.io/adventusio/packages/adventusio-packages.yml
  title: ''
  type: Packages
  url: packages/adventusio-packages.yml
- group: auth
  href: https://artifacts.apis.io/adventusio/security/adventusio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adventusio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/adventusio/llms/adventusio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adventusio-llms.txt
- group: agent
  href: https://artifacts.apis.io/adventusio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/adventusio/terms/adventusio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adventusio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adventusio/privacy/adventusio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adventusio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adventusio/compliance/adventusio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adventusio-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/adventusio/data-license/adventusio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adventusio-data-license.yml
created: '2026-09-09'
description: 'Adventus.io operates an international student recruitment marketplace that connects education institutions, recruitment agents and students. Recruiters manage student records, documents, academic achievements, applications and orders through a single platform; institutions publish courses, intakes and admissions criteria and receive applications back. The platform is backed by a live GraphQL API at api.adventus.io/graphql (47 queries, 30 mutations) which fronts an internal REST v2 origin, plus Adventus Drive analytics and Adventus Connect institution invitations. There is no public developer portal: the schema is discoverable by anonymous introspection but all student, order and institution data requires a bearer token issued to a partner account.'
image: https://adventus.io/wp-content/uploads/2026/07/adv_favicon.png
layout: provider
mcp_servers:
- description: Adventus.io ships NO MCP server. This is a DERIVED CANDIDATE tool list showing what an MCP server over the existing GraphQL contract could expose. Nothing here is published by the provider and no endp
  name: Adventus.io MCP Server
  slug: adventusio-mcp-yml
modified: '2026-09-09'
name: Adventus.io
nav: Providers
network: true
overview: 'Adventus.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, International Education, Student Recruitment, and Marketplace.


  Adventus.io''s developer surface includes signup flow, pricing, support, engineering blog, and 21 more developer resources.'
plans:
- name: Adventus.io Plans Pricing
  plan_count: 2
  slug: adventusio-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Adventus.io Rate Limits
  slug: adventusio-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 31.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 40.2
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 30.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adventusio/adventusio-2026-10-11T092904.png
security:
- kind: authentication
  name: Adventus.io Authentication
  slug: adventusio-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Adventus.io Domain Security
  slug: adventusio-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 5
skills:
- name: adventusio-authenticate
  slug: adventusio-authenticate
  url: https://artifacts.apis.io/adventusio/skills/adventusio-authenticate.md
- name: adventusio-handle-documents
  slug: adventusio-handle-documents
  url: https://artifacts.apis.io/adventusio/skills/adventusio-handle-documents.md
- name: adventusio-intake-scheduling
  slug: adventusio-intake-scheduling
  url: https://artifacts.apis.io/adventusio/skills/adventusio-intake-scheduling.md
- name: adventusio-manage-students
  slug: adventusio-manage-students
  url: https://artifacts.apis.io/adventusio/skills/adventusio-manage-students.md
- name: adventusio-track-applications
  slug: adventusio-track-applications
  url: https://artifacts.apis.io/adventusio/skills/adventusio-track-applications.md
slug: adventusio
tags:
- Company
- Education
- International Education
- Student Recruitment
- Marketplace
- GraphQL
- Higher Education
- EdTech
- Admissions
- Analytics
website: https://adventus.io/
---
