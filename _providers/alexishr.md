---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
  score: 3.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 0
  name: Alexis Agentic Access
  operation_count: 145
  slug: alexishr-agentic-access
  summary_line: 145 operations · 88 acting
api_count: 1
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/alexishr/well-known/alexishr-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alexishr-help-security.txt
- group: agent
  href: https://artifacts.apis.io/alexishr/well-known/alexishr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alexishr-well-known.yml
- group: other
  href: https://artifacts.apis.io/alexishr/hosts/alexishr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alexishr-hosts.yml
- group: other
  href: https://artifacts.apis.io/alexishr/vendors/alexishr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alexishr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alexishr.com/resources/compliance/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alexishr.com/resources/compliance/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://alexishr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://alexishr.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alexishr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.simployer.com/
- group: auth
  href: https://artifacts.apis.io/alexishr/security/alexishr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alexishr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alexishr.com/
coverage:
  checked: '2026-10-27'
  detail: No public developer documentation or API endpoints were found on alexishr.com.
  evidence:
  - status: 404
    url: https://alexishr.com/docs
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: AlexisHR offers an AI‑powered all‑in‑one HR platform that simplifies people operations, boosts productivity, and provides instant HR access via a chatbot. The solution reduces administrative overhead, improves employee experience, and streamlines tasks such as performance reviews, onboarding, and time‑off management.
image: https://cdn.prod.website-files.com/61238e313f9e39bb56bdeafb/664b5775727a2937d810e2fe_AlexisHR%20thumb.png
jsonld:
- class_count: 120
  name: Alexishr Context
  property_count: 166
  slug: alexishr-context
layout: provider
modified: '2026-10-26'
name: Alexis
nav: Providers
network: true
overview: 'Alexis publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include People Analytics, Payroll, AI Chatbot, Integration, and Onboarding.


  The Alexis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alexis'' developer surface includes pricing, engineering blog, documentation, API reference, and 8 more developer resources.'
plans:
- name: Alexis Plans Pricing
  plan_count: 0
  slug: alexishr-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Alexis API Rules
  rule_count: 18
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 5
  slug: alexishr-rules
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 18.8
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 17.5
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 22.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alexishr/alexishr-2026-11-03T120614.png
security:
- kind: authentication
  name: Alexis Authentication
  slug: alexishr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Alexis Domain Security
  slug: alexishr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: getmanyproject
  slug: alexishr-getmanyproject
  url: https://artifacts.apis.io/alexishr/skills/alexishr-getmanyproject.md
slug: alexishr
tags:
- People Analytics
- Payroll
- AI Chatbot
- Integration
- Onboarding
- Performance Management
- User Provisioning
website: https://alexishr.com/
---
