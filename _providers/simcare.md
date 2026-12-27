---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/simcare/plans/simcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simcare-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.simcare.ai/
- group: auth
  href: https://artifacts.apis.io/simcare/security/simcare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simcare-trust-center.yml
- group: design
  href: https://artifacts.apis.io/simcare/conformance/simcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simcare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simcare/llms/simcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simcare-llms.txt
- group: agent
  href: https://artifacts.apis.io/simcare/llms/simcare-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simcare-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/simcare/hosts/simcare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simcare-hosts.yml
- group: build
  href: https://artifacts.apis.io/simcare/integrations/simcare-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/simcare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/simcare/vendors/simcare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simcare-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://simcare.ai/docs/fieldx/students/step-1-getting-started-and-clearance-tasks
- group: auth
  href: https://artifacts.apis.io/simcare/security/simcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simcare.ai
- group: docs
  title: ''
  type: Documentation
  url: https://simcare.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://simcare.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://simcare.ai/news
- group: operate
  title: ''
  type: Support
  url: https://simcare.ai/support
- group: start
  title: ''
  type: Login
  url: https://app.simcare.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simcare.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simcare.ai/terms-and-conditions
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://simcare.ai/accessibility
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.simcare.ai/?tab=subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://simcare.ai/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://simcare.ai/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: SimCare publishes only end-user product docs (simcare.ai/docs, Mintlify) and LMS LTI integration guides; no public API reference, OpenAPI or developer program exists, api.simcare.ai serves only a "Welcome to Soma Lab!" health string and app.simcare.ai/mcp returns 401 to every path.
  evidence:
  - status: 200
    url: https://simcare.ai/docs/llms.txt
  - status: 200
    url: https://api.simcare.ai/
  - status: 401
    url: https://app.simcare.ai/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'SimCare (Soma Lab, Inc. d/b/a SimCare AI, New York) builds AI client simulations for counseling, social work, marriage and family therapy, nutrition and teacher education programs: students practice with AI avatar clients and receive rubric-aligned feedback, annotated transcripts and skills reports. It also offers FieldX, a free field-experience platform for placements, evaluations, hours and accreditation tracking, Meet for recorded supervision sessions, and Benchmark for program assessment. Integrates with Canvas and Blackboard via LTI; no public developer API is published. Backed by Y Combinator.'
image: https://simcare.ai/assets/simcare-bold-indigo.png
layout: provider
modified: '2026-12-23'
name: SimCare
nav: Providers
network: true
overview: 'SimCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Healthcare Education, Simulation, and Artificial Intelligence.


  SimCare''s developer surface includes getting-started guide, documentation, engineering blog, support, and 19 more developer resources.'
plans:
- name: SimCare Plans Pricing
  plan_count: 3
  slug: simcare-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: SimCare Rate Limits
  slug: simcare-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 18.4
      score: 33.4
      weight: 0.15
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SimCare Domain Security
  slug: simcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SimCare Trust Center
  slug: simcare-trust-center
  summary_line: HIPAA
slug: simcare
tags:
- Company
- Education
- Healthcare Education
- Simulation
- Artificial Intelligence
- Counseling
- LTI
website: https://simcare.ai
---
