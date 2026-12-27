---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.leminnow.com
  baseurl_source: declared
  description: Server-side CAPTCHA answer verification.
  name: Capy Inc. Verification API
  slug: capy-inc-verification-api
artifact_total: 7
collections:
- collection_type: open
  name: Lemin Captcha Verification API
  slug: open-capy-inc-verification-api
common:
- group: other
  href: https://artifacts.apis.io/capy-inc/overlays/capy-inc-captcha-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capy-inc-captcha-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://leminnow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.leminnow.com/knowledge/developers-guide
- group: docs
  title: ''
  type: Documentation
  url: https://help.leminnow.com/knowledge/developers-guide
- group: docs
  title: ''
  type: APIReference
  url: https://help.leminnow.com/knowledge/verifying-a-lemin-captcha-answer
- group: start
  title: ''
  type: GettingStarted
  url: https://help.leminnow.com/knowledge/obtaining-the-javascript-code-for-lemin-captcha
- group: operate
  title: ''
  type: Support
  url: https://help.leminnow.com/knowledge/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://leminnow.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.leminnow.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.leminnow.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leminnow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leminnow.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leminnow
- group: build
  href: https://artifacts.apis.io/capy-inc/packages/capy-inc-packages.yml
  title: ''
  type: Packages
  url: packages/capy-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/capy-inc/packages/capy-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/capy-inc-packages.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/components/capy-inc-components.yml
  title: ''
  type: Components
  url: components/capy-inc-components.yml
- group: auth
  href: https://artifacts.apis.io/capy-inc/authentication/capy-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capy-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/conventions/capy-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capy-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/errors/capy-inc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/capy-inc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/lifecycle/capy-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capy-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/conformance/capy-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capy-inc-conformance.yml
- group: design
  href: https://artifacts.apis.io/capy-inc/data-model/capy-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/capy-inc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/capy-inc/mcp/capy-inc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/capy-inc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/capy-inc/llms/capy-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capy-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/capy-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/capy-inc/plans/capy-inc-plans.yml
  title: ''
  type: Plans
  url: plans/capy-inc-plans.yml
- group: auth
  href: https://artifacts.apis.io/capy-inc/security/capy-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capy-inc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/capy-inc/terms/capy-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capy-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capy-inc/privacy/capy-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capy-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capy-inc/eligibility/capy-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capy-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/capy-inc/ai-preferences/capy-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/capy-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/capy-inc/data-license/capy-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capy-inc-data-license.yml
created: '2026-07-17'
description: 'Capy Inc. operates Lemin Captcha, a gamified bot-prevention and CAPTCHA service that replaces traditional image-selection challenges with playful, brandable puzzle games. Lemin protects websites and apps from automated attacks such as account takeover and credential stuffing while improving the human experience: the company reports puzzles are solved in roughly five seconds (versus eighteen for legacy CAPTCHAs) with far lower abandonment. Developers embed a client-side widget (available as first-party React, Angular, and Vue components on npm), then verify the visitor''s encrypted answer server-side against the Lemin verification API using their account private key. Capy Inc. is a 500 Global portfolio company.'
image: https://leminnow.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Capy Inc.
nav: Providers
network: true
overview: 'Capy Inc. publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Verification API. Tagged areas include Company, Security, CAPTCHA, Bot Detection, and Bot Prevention.


  The Capy Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  Capy Inc.''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Capy Inc. Plans
  plan_count: 2
  slug: capy-inc-plans
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Capy Inc. API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: capy-inc-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 14.1
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/capy-inc/capy-inc-2026-08-17T083008.png
security:
- kind: authentication
  name: Capy Inc. Authentication
  slug: capy-inc-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Capy Inc. Domain Security
  slug: capy-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Verify a Lemin CAPTCHA answer
  slug: capy-inc-verify-captcha
  url: https://artifacts.apis.io/capy-inc/skills/capy-inc-verify-captcha.md
slug: capy-inc
tags:
- Company
- Security
- CAPTCHA
- Bot Detection
- Bot Prevention
- Fraud Prevention
- Account Takeover
- Authentication
- Web Security
- Developer Tools
website: https://leminnow.com
---
