---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Konnectify offers a RESTful API for managing integrations, agents, and workflows. Documentation is available at the developer portal.
  name: Konnectify API
  slug: konnectify-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/konnectify/plans/konnectify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/konnectify-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/konnectify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/konnectify/authentication/konnectify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/konnectify-authentication.yml
- group: agent
  href: https://artifacts.apis.io/konnectify/llms/konnectify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/konnectify-llms.txt
- group: other
  href: https://artifacts.apis.io/konnectify/hosts/konnectify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/konnectify-hosts.yml
- group: other
  href: https://artifacts.apis.io/konnectify/vendors/konnectify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/konnectify-vendors.yml
- group: auth
  href: https://artifacts.apis.io/konnectify/security/konnectify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konnectify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://konnectify.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://konnectify.co/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://konnectify.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://konnectify.co/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.konnectify.co/support/home
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.konnectify.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://konnectify.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konnectify.co/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://konnectify.co/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://konnectify.co/sign-up
- group: start
  title: ''
  type: Login
  url: https://konnectify.co/login
- group: commercial
  href: https://artifacts.apis.io/konnectify/terms/konnectify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/konnectify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/konnectify/privacy/konnectify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/konnectify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/konnectify/compliance/konnectify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/konnectify-compliance.yml
- group: other
  href: https://artifacts.apis.io/konnectify/eligibility/konnectify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/konnectify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/konnectify/ai-preferences/konnectify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/konnectify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/konnectify/data-license/konnectify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/konnectify-data-license.yml
created: '2026-10-20'
description: Konnectify provides an AI‑powered integration platform that enables businesses to connect SaaS applications, automate workflows, and embed AI agents directly into their products. The service offers a visual workflow builder, pre‑built connectors for popular tools like Salesforce, HubSpot, and ChatGPT, and a robust API for custom integrations. Konnectify emphasizes security with a dedicated Trust Center, transparent pricing, and extensive documentation to help developers get started quickly.
layout: provider
modified: '2026-10-20'
name: Konnectify
nav: Providers
network: true
overview: 'Konnectify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Integration Platform, Artificial Intelligence, Automation, Software-as-a-Service, and Low-Code.


  Konnectify''s developer surface includes authentication, getting-started guide, documentation, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Konnectify Plans Pricing
  plan_count: 5
  slug: konnectify-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 34.4
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konnectify/konnectify-2026-11-03T134512.png
security:
- kind: authentication
  name: Konnectify Authentication
  slug: konnectify-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Konnectify Domain Security
  slug: konnectify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: konnectify
tags:
- Integration Platform
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Low-Code
website: https://konnectify.co/
---
