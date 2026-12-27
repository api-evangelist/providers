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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lizzyai/plans/lizzyai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lizzyai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lizzyai/security/lizzyai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lizzyai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lizzyai.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.lizzyai.com
- group: start
  title: ''
  type: Login
  url: https://app.lizzyai.com
- group: commercial
  title: ''
  type: Pricing
  url: https://lizzyai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://lizzyai.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://lizzyai.com/guides/manual.pdf
- group: operate
  title: ''
  type: Support
  url: https://lizzyai.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://lizzyai.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lizzyai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lizzyai.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lizzyai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/lizzyaicom
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChCtHnYgOUw-XXwwOk_7vNA
- group: commercial
  href: https://artifacts.apis.io/lizzyai/terms/lizzyai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lizzyai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lizzyai/privacy/lizzyai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lizzyai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lizzyai/eligibility/lizzyai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lizzyai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lizzyai/ai-preferences/lizzyai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lizzyai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lizzyai/data-license/lizzyai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lizzyai-data-license.yml
created: '2026-07-17'
description: Lizzy is a generative-AI platform for legal professionals, delivering a secure Gen AI workspace across all practice areas through both a web application and a Microsoft Word/Outlook add-in. It supports contract drafting, review, analysis, and proofreading, customizable legal workflows and playbooks, in-document citations, redlining and track-changes, and the handling of long, scanned, watermarked, and multiple documents. A multi-LLM approach routes each task to the most capable model, and firms can train a private model that embeds their own know-how. Built for enterprise IT with a zero-trust architecture, no training on customer data, PII anonymization, SSO via SAML and OAuth 2.0, and shared, VPC, or self-hosted deployment options.
image: https://lizzyai.com/images/preview.png
layout: provider
modified: '2026-07-20'
name: Lizzyai
nav: Providers
network: true
overview: 'Lizzyai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal AI, Generative AI, and Artificial Intelligence.


  Lizzyai''s developer surface includes signup flow, pricing, engineering blog, documentation, support, FAQ, YouTube channel, and 13 more developer resources.'
plans:
- name: Lizzyai Plans Pricing
  plan_count: 4
  slug: lizzyai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lizzyai/lizzyai-2026-07-25T225411.png
security:
- kind: domain-security
  name: Lizzyai Domain Security
  slug: lizzyai-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: lizzyai
tags:
- Company
- Legal
- Legal AI
- Generative AI
- Artificial Intelligence
- Legal Tech
- Document Management
- Contract Review
- Software-as-a-Service
website: https://lizzyai.com/
---
