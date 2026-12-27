---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/siena/plans/siena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siena-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://siena.cx/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.siena.cx/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.siena.cx/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.siena.cx/blog
- group: start
  title: ''
  type: Login
  url: https://app.siena.cx/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siena.cx/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siena.cx/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.siena.cx/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.siena.cx/
- group: agent
  href: https://artifacts.apis.io/siena/llms/siena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siena-llms.txt
- group: auth
  href: https://artifacts.apis.io/siena/security/siena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siena-domain-security.yml
- group: design
  href: https://artifacts.apis.io/siena/lifecycle/siena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/siena-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/siena/security/siena-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/siena-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sienaai.trust.site/
- group: auth
  href: https://artifacts.apis.io/siena/security/siena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/siena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/siena/security/siena-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/siena-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/siena/terms/siena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/siena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/siena/privacy/siena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/siena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/siena/compliance/siena-compliance.yml
  title: ''
  type: Attestations
  url: compliance/siena-compliance.yml
- group: other
  href: https://artifacts.apis.io/siena/eligibility/siena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/siena-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/siena/ai-preferences/siena-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/siena-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/siena/data-license/siena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/siena-data-license.yml
created: '2026-07-17'
description: Siena AI is an empathic AI agent platform built for commerce brands. It combines AI automation with human empathy to handle customer service across email, chat, SMS, social, and WhatsApp, and integrates with Shopify, Gorgias, Zendesk, Kustomer, Recharge, Klaviyo and 20+ commerce tools. Its agents cover support, shopping, reviews, QA, order tracking, and post-purchase workflows, letting brands automate 60-80% of support tickets while preserving brand voice. Siena is backed by Sierra Ventures and holds SOC 2 Type II, GDPR, CPRA, and HIPAA compliance.
image: https://framerusercontent.com/assets/FHZo6GH2CeM1egfYU9t6ZdbpY.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.siena.cx over HTTP.
  name: Siena MCP Server
  slug: siena
modified: '2026-07-21'
name: Siena
nav: Providers
network: true
overview: 'Siena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Customer Experience.


  Siena''s developer surface includes documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Siena Plans Pricing
  plan_count: 3
  slug: siena-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 17.9
      score: 24.7
      weight: 0.15
    base: 28.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 23.8
  previous_composite: 29.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/siena/siena-2026-09-02T155403.png
security:
- kind: domain-security
  name: Siena Domain Security
  slug: siena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Siena Vulnerability Disclosure
  slug: siena-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Siena Trust Center
  slug: siena-trust-center
  summary_line: SOC 2 Type II, GDPR, CPRA, HIPAA
slug: siena
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Customer Experience
- Conversational AI
- E-Commerce
- Support Automation
website: https://siena.cx/
---
