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
  url: https://www.elevate.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.elevate.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.elevate.ai/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.elevate.ai/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://user.elevateaccounts.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elevate.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elevate.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.elevate.ai/legal/security
- group: design
  href: https://artifacts.apis.io/elevate/conformance/elevate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elevate-conformance.yml
- group: auth
  href: https://artifacts.apis.io/elevate/security/elevate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/elevate/llms/elevate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elevate-llms.txt
- group: commercial
  href: https://artifacts.apis.io/elevate/terms/elevate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elevate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elevate/privacy/elevate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elevate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elevate/eligibility/elevate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elevate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elevate/ai-preferences/elevate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elevate-ai-preferences.yml
created: '2026-07-17'
description: Elevate is an AI-powered, cloud-native consumer-directed benefits administration platform for health savings accounts (HSAs), flexible spending accounts (FSAs), health reimbursement arrangements (HRAs), and commuter, lifestyle, and family-forming accounts. Built API-first and white-label, the platform lets benefits administrators, third-party administrators (TPAs), PEOs, brokers, financial institutions, and health plans embed real-time account management, instant claims processing, and reimbursement into their own front ends. Members view, plan, and manage every pre-tax benefit from a single web and mobile dashboard with one card across all accounts. Founded in 2020, Elevate is backed by Anthemis, Fin Capital, Norwest Venture Partners, Greycroft, Bowery Capital, Firebolt Ventures, and SaaS Ventures. Its complete API set is partner-gated (access via demo/contract); the platform is HIPAA and AICPA SOC compliant.
image: https://cdn.prod.website-files.com/6537d1496ae55969d9298a91/65b7a3bce315fecbf36ef612_Elevate%20Open%20Graph%20Image.png
layout: provider
modified: '2026-07-19'
name: Elevate
nav: Providers
network: true
overview: 'Elevate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits Administration, Health Savings, Flexible Spending Accounts, and HRA.


  Elevate''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elevate/elevate-2026-07-25T213134.png
security:
- kind: domain-security
  name: Elevate Domain Security
  slug: elevate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevate
tags:
- Company
- Benefits Administration
- Health Savings
- Flexible Spending Accounts
- HRA
- Fintech
- Insurtech
- Employee Benefits
- White Label
- Embedded Finance
website: https://www.elevate.ai/
---
