---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/viktor/plans/viktor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viktor-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://viktor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://viktor.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://viktor.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://viktor.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.viktor.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.viktor.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.viktor.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://viktor.com/blog
- group: operate
  title: ''
  type: Support
  url: https://viktor.com/contact-sales
- group: auth
  title: ''
  type: Compliance
  url: https://viktor.com/security
- group: operate
  href: https://artifacts.apis.io/viktor/changelog/viktor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viktor-changelog.yml
- group: agent
  href: https://artifacts.apis.io/viktor/llms/viktor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viktor-llms.txt
- group: design
  href: https://artifacts.apis.io/viktor/conformance/viktor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viktor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/viktor/security/viktor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/viktor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/viktor/security/viktor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viktor-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getviktor/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/viktor__com
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getviktor_com
- group: commercial
  href: https://artifacts.apis.io/viktor/terms/viktor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viktor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viktor/privacy/viktor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viktor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viktor/compliance/viktor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/viktor-compliance.yml
- group: other
  href: https://artifacts.apis.io/viktor/eligibility/viktor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viktor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viktor/ai-preferences/viktor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viktor-ai-preferences.yml
created: '2026-07-17'
description: 'Viktor is an autonomous AI employee that lives inside Slack and Microsoft Teams, connects to 3,200+ business tools, and completes real work rather than just answering questions: pulling and reconciling data, generating reports and dashboards, running scheduled and proactive automations, writing code and managing pull requests, and operating CRM, ads, and analytics workflows. Integrations authenticate via managed OAuth (no API keys pasted into chat), sensitive actions can require human approval, and the product does not train on customer data. Built by Zeta Labs and used by 45,000+ teams, Viktor is backed by a $75M Series A led by Accel and holds SOC 2, ISO 27001, GDPR, CCPA, and CASA Tier 3 posture. Viktor is a product/company profile in the API Evangelist network; it publishes no formal public developer API or OpenAPI specification, so this record captures its developer-adjacent surface (llms.txt, changelog, security/compliance, domain security).'
image: https://viktor.com/assets/brand/logos/viktor-logo-color.svg
layout: provider
modified: '2026-07-21'
name: Viktor
nav: Providers
network: true
overview: 'Viktor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Artificial Intelligence, AI Agents, and Automation.


  Viktor''s developer surface includes documentation, getting-started guide, pricing, signup flow, engineering blog, support, changelog, and 17 more developer resources.'
plans:
- name: Viktor Plans Pricing
  plan_count: 3
  slug: viktor-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 27.4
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
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viktor/viktor-2026-09-02T165907.png
security:
- kind: domain-security
  name: Viktor Domain Security
  slug: viktor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Viktor Trust Center
  slug: viktor-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: viktor
tags:
- Company
- Cloud Saas
- Artificial Intelligence
- AI Agents
- Automation
- Slack
- Microsoft Teams
- Productivity
- Workflows
website: https://viktor.com/
---
