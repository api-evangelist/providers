---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.eloquentai.co
- group: auth
  href: https://artifacts.apis.io/eloquentai/security/eloquentai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloquentai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/eloquentai/lifecycle/eloquentai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eloquentai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eloquentai.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.eloquentai.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eloquentai.co
- group: company
  title: ''
  type: Blog
  url: https://www.eloquentai.co/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Eloquent-AI
- group: start
  title: ''
  type: Login
  url: https://platform.eloquentai.co/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eloquentai.co/information/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eloquentai.co/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/eloquentai/terms/eloquentai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eloquentai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eloquentai/privacy/eloquentai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eloquentai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eloquentai/eligibility/eloquentai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eloquentai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eloquentai/ai-preferences/eloquentai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eloquentai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eloquentai/data-license/eloquentai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eloquentai-data-license.yml
created: '2026-07-17'
description: Eloquent AI builds autonomous AI operators for financial services and other regulated industries, automating complex customer operations end-to-end without requiring engineering or custom APIs. Its agents observe standard operating procedures and team actions, then securely drive CRMs, browsers, and desktop applications to resolve inquiries, process refunds, and manage returns. Marquee products include Fixer (a 24/7 autonomous customer-service agent), Closer (an AI sales representative), Navigator (an onboarding and support co-pilot), and Custom Agent (tailored enterprise agents). The platform layers a self-healing engine and an evals framework for quality assurance and regulatory compliance, and deploys across email, chat, SMS, WhatsApp, and voice with integrations into Salesforce, Zendesk, HubSpot, and Stripe. Founded in 2025 and based in San Francisco, it serves banking, insurance, fintech, cash advance, debt recovery, and SaaS. This profile was surfaced as a portfolio-company
  lead and enriched by the API Evangelist pipeline; the developer documentation portal is currently password-protected, so no public API specification is available yet.
image: https://eloquentai.co/og-image.png
layout: provider
modified: '2026-07-19'
name: Eloquent AI
nav: Providers
network: true
overview: 'Eloquent AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Customer Support Automation.


  Eloquent AI''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eloquentai/eloquentai-2026-07-25T213210.png
security:
- kind: domain-security
  name: Eloquent AI Domain Security
  slug: eloquentai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eloquentai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Customer Support Automation
- Financial Services
- Fintech
- Regulated Industries
website: https://www.eloquentai.co
---
