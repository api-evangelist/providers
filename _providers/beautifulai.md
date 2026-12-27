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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/beautifulai/plans/beautifulai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beautifulai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.beautiful.ai
- group: operate
  title: Help Center
  type: Support
  url: https://support.beautiful.ai
- group: company
  title: ''
  type: Blog
  url: https://www.beautiful.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beautiful.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.beautiful.ai/onboarding
- group: start
  title: ''
  type: Login
  url: https://www.beautiful.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beautiful.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beautiful.ai/privacy-policy
- group: design
  href: https://artifacts.apis.io/beautifulai/conformance/beautifulai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beautifulai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.beautiful.ai/security
- group: auth
  href: https://artifacts.apis.io/beautifulai/security/beautifulai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beautifulai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/beautifulai/security/beautifulai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beautifulai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.beautiful.ai/security
- group: auth
  href: https://artifacts.apis.io/beautifulai/security/beautifulai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beautifulai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/beautifulai/terms/beautifulai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beautifulai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beautifulai/privacy/beautifulai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beautifulai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beautifulai/compliance/beautifulai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/beautifulai-compliance.yml
- group: other
  href: https://artifacts.apis.io/beautifulai/eligibility/beautifulai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beautifulai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beautifulai/ai-preferences/beautifulai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beautifulai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beautifulai/data-license/beautifulai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beautifulai-data-license.yml
created: '2026-07-17'
description: Beautiful.ai is an AI-powered presentation software platform that helps individuals and teams create professional, on-brand presentations quickly. Its "Smart Slides" engine auto-aligns layouts across 300+ customizable templates, adjusting spacing, alignment, and hierarchy automatically, while a "Create with AI" workflow turns prompts, outlines, or documents into polished decks. The platform adds theme and brand controls (locked colors, fonts, logos, footers), data-linked charts and visualizations, slide animations and voice-over narration, viewer analytics, and secure sharing. It integrates with Slack, PowerPoint (add-in), Webex, and a custom ChatGPT GPT. Beautiful.ai is backed by General Catalyst and Trinity Ventures and serves freelancers, consultants, agencies, SMBs, and enterprises for sales, marketing, pitch, reporting, and training use cases. The company does not currently publish a public developer API, SDK, or developer portal; this profile captures its company identity,
  security/compliance posture, and domain security.
image: https://cdn.prod.website-files.com/59deb588800ae30001ec19c9/679345319c7f2f3d2301228b_Open%20Graph_final.jpg
layout: provider
modified: '2026-07-18'
name: beautiful.ai
nav: Providers
network: true
overview: 'beautiful.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Presentations, Slides, and Design.


  beautiful.ai''s developer surface includes support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: beautiful.ai Plans Pricing
  plan_count: 5
  slug: beautifulai-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 28.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 30.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beautifulai/beautifulai-2026-07-25T202601.png
security:
- kind: domain-security
  name: beautiful.ai Domain Security
  slug: beautifulai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: beautiful.ai Vulnerability Disclosure
  slug: beautifulai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: beautiful.ai Trust Center
  slug: beautifulai-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA, PCI DSS
slug: beautifulai
tags:
- Company
- Artificial Intelligence
- Presentations
- Slides
- Design
- Productivity
- Collaboration
- Software-as-a-Service
website: https://www.beautiful.ai
---
