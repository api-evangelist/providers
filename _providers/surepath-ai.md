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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: StatusPage
  url: https://status.surepath.ai/
- group: design
  href: https://artifacts.apis.io/surepath-ai/lifecycle/surepath-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/surepath-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/surepath-ai/well-known/surepath-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surepath-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/surepath-ai/hosts/surepath-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surepath-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/surepath-ai/vendors/surepath-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surepath-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.f5.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.f5.com/company/news
- group: other
  title: ''
  type: Leadership
  url: https://www.f5.com/company/leadership
- group: company
  title: ''
  type: Website
  url: https://www.surepath.ai
- group: company
  title: ''
  type: Blog
  url: https://www.f5.com/company/blog
- group: operate
  title: ''
  type: Support
  url: https://www.f5.com/support
- group: start
  title: ''
  type: Login
  url: https://admin.surepath.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surepath.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.surepath.ai/legal/software-subscription-agreement
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.surepath.ai/
- group: auth
  href: https://artifacts.apis.io/surepath-ai/security/surepath-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surepath-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/surepath-ai/terms/surepath-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/surepath-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/surepath-ai/privacy/surepath-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/surepath-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/surepath-ai/eligibility/surepath-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/surepath-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/surepath-ai/ai-preferences/surepath-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/surepath-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/surepath-ai/data-license/surepath-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/surepath-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: SurePath AI was acquired by F5 and www.surepath.ai now redirects to F5's Workforce AI Security product page; it publishes no API docs or contract, and its only machine surfaces are OAuth discovery documents on api.surepath.ai plus the admin console, status page and trust center.
  evidence:
  - status: 200
    url: https://www.surepath.ai
  - status: 404
    url: https://www.surepath.ai/llms.txt
  - status: 200
    url: https://status.surepath.ai/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: SurePath AI (now part of F5) is an enterprise AI governance and security platform that lets organizations safely adopt generative AI across their workforce. The platform gives security and IT teams visibility into GenAI usage by recording conversations, mitigates risk by detecting and redacting sensitive data in prompts and enforcing role-based access guardrails to public and private models, and increases safe adoption through a branded enterprise GenAI portal that enriches interactions with enterprise data. It is delivered as a SaaS product with an admin console rather than a public developer API, and maintains SOC 2 compliance.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/surepath-ai.png
layout: provider
modified: '2026-11-07'
name: SurePath AI
nav: Providers
network: true
overview: 'SurePath AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Governance, AI Security, and Generative AI.


  SurePath AI''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 17.9
      score: 25.7
      weight: 0.15
    base: 18.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 16.7
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/surepath-ai/surepath-ai-2026-09-02T161310.png
security:
- kind: domain-security
  name: SurePath AI Domain Security
  slug: surepath-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: surepath-ai
tags:
- Company
- Artificial Intelligence
- AI Governance
- AI Security
- Generative AI
- Enterprise AI
- Data Loss Prevention
- Compliance
website: https://www.surepath.ai
---
