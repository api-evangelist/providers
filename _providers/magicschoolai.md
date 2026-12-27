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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MagicSchool AI platform, documented at the Help Center.
  name: MagicSchool AI API
  slug: magicschool-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/magicschoolai/plans/magicschoolai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicschoolai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.magicschool.ai/privacy-security/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/magicschoolai/llms/magicschoolai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicschoolai-llms.txt
- group: auth
  href: https://artifacts.apis.io/magicschoolai/well-known/magicschoolai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magicschoolai-security.txt
- group: auth
  href: https://artifacts.apis.io/magicschoolai/well-known/magicschoolai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magicschoolai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/magicschoolai/well-known/magicschoolai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicschoolai-well-known.yml
- group: other
  href: https://artifacts.apis.io/magicschoolai/hosts/magicschoolai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicschoolai-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicschoolai/vendors/magicschoolai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicschoolai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magicschool.ai/privacy-security/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.magicschool.ai/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magicschool.ai/privacy-security/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.magicschool.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.magicschool.ai/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.magicschool.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.magicschool.ai/
- group: auth
  href: https://artifacts.apis.io/magicschoolai/security/magicschoolai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magicschoolai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magicschoolai/security/magicschoolai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magicschoolai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magicschoolai/security/magicschoolai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicschoolai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magicschool.ai
coverage:
  checked: '2026-12-15'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found; the Help Center provides only HTML documentation.
  evidence:
  - status: 200
    url: https://help.magicschool.ai/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MagicSchool provides an AI platform for school districts that offers tools for teachers, students, and administrators, including presentation, lesson plan, and quiz generators. The platform emphasizes privacy and security with SOC 2 certification and FERPA/COPPA compliance, and integrates with existing education systems such as Google Docs and Canvas. It aims to support classroom workflows, personalize learning, and improve student outcomes.
image: https://cdn.prod.website-files.com/645187265d5e5e386be40629/69ceae79868b0ed8e9c46587_Open_Graph_HOME_APR2.jpg
layout: provider
modified: '2026-12-15'
name: Magicschoolai
nav: Providers
network: true
overview: 'Magicschoolai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Education, School Districts, Classroom Tools, Presentation Generator, and Student Learning.


  Magicschoolai''s developer surface includes support, pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Magicschoolai Plans Pricing
  plan_count: 4
  slug: magicschoolai-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.4
      score: 28.7
      weight: 0.15
    base: 25.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Magicschoolai Domain Security
  slug: magicschoolai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Magicschoolai Vulnerability Disclosure
  slug: magicschoolai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Magicschoolai Trust Center
  slug: magicschoolai-trust-center
  summary_line: trust center published
slug: magicschoolai
tags:
- AI Education
- School Districts
- Classroom Tools
- Presentation Generator
- Student Learning
- Privacy
- Integration
website: https://www.magicschool.ai
---
