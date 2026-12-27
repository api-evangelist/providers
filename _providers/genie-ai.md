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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/genie-ai/plans/genie-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genie-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.genieai.co
- group: company
  title: ''
  type: About
  url: https://www.genieai.co/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.genieai.co/en-gb/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.genieai.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.genieai.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.genieai.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.genieai.co/product-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genieai.co/privacy-notice
- group: operate
  title: ''
  type: Support
  url: https://www.genieai.co/customer-support
- group: auth
  href: https://artifacts.apis.io/genie-ai/security/genie-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/genie-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.genieai.co/
- group: auth
  href: https://artifacts.apis.io/genie-ai/security/genie-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genie-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/genie-ai/well-known/genie-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genie-ai-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/genie-ai/terms/genie-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genie-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genie-ai/privacy/genie-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genie-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genie-ai/eligibility/genie-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genie-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genie-ai/ai-preferences/genie-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genie-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genie-ai/data-license/genie-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genie-ai-data-license.yml
created: '2026-07-17'
description: Genie AI is a legal-AI platform that helps business and legal teams draft, review, edit, and negotiate contracts autonomously. Founded in 2017 by founders trained by Google DeepMind, Genie is built on a patent-pending architecture called Eidetic Intelligence that gives its agents effectively unlimited memory across documents, negotiations, and organizational knowledge to reduce hallucination. The product ships autonomous contract drafting and review, multi-document deal management, risk analysis against organizational playbooks, tracked-changes negotiation, template automation, and one of the world's largest open legal libraries (500+ customizable templates and thousands of clauses across 150+ jurisdictions). Genie exposes an API and MCP connectors plus native integrations with email, CRM, cloud storage, and eSign on its Enterprise tier. The company is ISO 27001 and SOC 2 Type 2 certified, does not train on customer data, and raised a Series A led by GV (Google Ventures) with
  Khosla Ventures.
image: https://www.genieai.co/favicon.ico
layout: provider
modified: '2026-07-19'
name: Genie AI
nav: Providers
network: true
overview: 'Genie AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal, Legal Tech, and Contracts.


  Genie AI''s developer surface includes pricing, engineering blog, signup flow, support, and 15 more developer resources.'
plans:
- name: Genie AI Plans Pricing
  plan_count: 6
  slug: genie-ai-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genie-ai/genie-ai-2026-07-25T215617.png
security:
- kind: domain-security
  name: Genie AI Domain Security
  slug: genie-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Genie AI Trust Center
  slug: genie-ai-trust-center
  summary_line: ISO 27001, SOC 2 Type 2, GDPR
slug: genie-ai
tags:
- Company
- Artificial Intelligence
- Legal
- Legal Tech
- Contracts
- Contract Management
- Legal AI
- Document Automation
- Compliance
- Agents
website: https://www.genieai.co
---
