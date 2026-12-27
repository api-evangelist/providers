---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
- group: company
  title: ''
  type: Website
  url: https://www.motiva.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.plugin.motiva.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.plugin.motiva.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.plugin.motiva.ai/en/collections/173873-getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.motiva.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://help.plugin.motiva.ai/en/articles/3003565-how-much-does-motiva-ai-cost
- group: start
  title: ''
  type: SignUp
  url: https://www.motiva.ai/get-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.motiva.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.motiva.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.motiva.ai/data-protection/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Motiva-AI
- group: build
  title: ''
  type: Integrations
  url: https://cloudmarketplace.oracle.com/marketplace/en_US/listing/28113790
- group: auth
  title: ''
  type: Compliance
  url: https://www.motiva.ai/data-protection/
- group: auth
  href: https://artifacts.apis.io/motiva/security/motiva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/motiva-trust-center.yml
- group: design
  href: https://artifacts.apis.io/motiva/conformance/motiva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motiva-conformance.yml
- group: auth
  href: https://artifacts.apis.io/motiva/security/motiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motiva-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/motiva/llms/motiva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motiva-llms.txt
- group: build
  href: https://artifacts.apis.io/motiva/packages/motiva-packages.yml
  title: ''
  type: Packages
  url: packages/motiva-packages.yml
- group: commercial
  href: https://artifacts.apis.io/motiva/plans/motiva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motiva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motiva/rate-limits/motiva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motiva-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/motiva/lifecycle/motiva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/motiva-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/motiva/terms/motiva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motiva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motiva/privacy/motiva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motiva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motiva/compliance/motiva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/motiva-compliance.yml
- group: other
  href: https://artifacts.apis.io/motiva/eligibility/motiva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motiva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/motiva/ai-preferences/motiva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/motiva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/motiva/data-license/motiva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/motiva-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Motiva ships only as an installed Oracle Eloqua connector plus a customer web app — its one API-shaped host, api.motiva.ai, returns HTTP 403 {"message":"Forbidden"} on every anonymous path including all of /.well-known/, and the complete public Help Center index at help.plugin.motiva.ai/llms.txt (HTTP 200) documents connector setup with no API reference, no endpoint, no key issuance and no spec anywhere.
  evidence:
  - status: 403
    url: https://api.motiva.ai/openapi.json
  - status: 403
    url: https://api.motiva.ai/.well-known/agent-card.json
  - status: 200
    url: https://help.plugin.motiva.ai/llms.txt
  - status: 202
    url: https://www.motiva.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Motiva AI is an artificial-intelligence layer for enterprise email marketing that plugs into Oracle Eloqua and other marketing-automation platforms to automate campaign decision-making. It runs multivariate (A/B/n) message testing, patented per-contact send-time optimization, frequency management, list and dark-pool cleanup via Smart Suppress, audience discovery, and generative-AI email content through Motiva Generator (including private-label custom LLMs). Motiva is delivered as an installed connector rather than a public developer API, is trusted by enterprises such as Cisco and Thermo Fisher, and maintains SOC 1/2/3 and ISO 27001 compliance with GDPR and HIPAA support.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motiva.png
layout: provider
modified: '2026-08-13'
name: Motiva
nav: Providers
network: true
overview: 'Motiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Email Marketing, Marketing Automation, and Artificial Intelligence.


  Motiva''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Motiva Plans Pricing
  plan_count: 1
  slug: motiva-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Motiva Rate Limits
  slug: motiva-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 17.9
      score: 6.4
      weight: 0.15
    base: 24.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motiva/motiva-2026-08-07T184328.png
security:
- kind: domain-security
  name: Motiva Domain Security
  slug: motiva-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Motiva Trust Center
  slug: motiva-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO 27001, SSAE 16, GDPR, HIPAA
slug: motiva
tags:
- Company
- Marketing
- Email Marketing
- Marketing Automation
- Artificial Intelligence
- Machine Learning
- Generative AI
- Oracle Eloqua
- Personalization
website: https://www.motiva.ai/
---
