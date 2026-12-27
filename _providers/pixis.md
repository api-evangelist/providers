---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://pixis.ai/
- group: company
  title: ''
  type: Blog
  url: https://pixis.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixis.ai/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pixisai
- group: docs
  title: ''
  type: Documentation
  url: https://prism-docs.pixis.ai/
- group: operate
  title: ''
  type: Support
  url: https://pixis.ai/contact/
- group: start
  title: ''
  type: SignUp
  url: https://pixis.ai/prismsignup/
- group: auth
  href: https://artifacts.apis.io/pixis/security/pixis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pixis/well-known/pixis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pixis/authentication/pixis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixis/scopes/pixis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pixis-scopes.yml
- group: design
  href: https://artifacts.apis.io/pixis/conformance/pixis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pixis/security/pixis-trust-center.yml
  title: ''
  type: Compliance
  url: security/pixis-trust-center.yml
- group: design
  href: https://artifacts.apis.io/pixis/conventions/pixis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pixis-conventions.yml
- group: design
  href: https://artifacts.apis.io/pixis/lifecycle/pixis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pixis-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/pixis/plans/pixis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixis/rate-limits/pixis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixis-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/pixis/llms/pixis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixis-llms.txt
- group: other
  href: https://artifacts.apis.io/pixis/privacy/pixis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pixis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pixis/compliance/pixis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pixis-compliance.yml
created: '2026-07-17'
description: 'Pixis is an AI-powered advertising and marketing platform for consumer brands, built on proprietary codeless AI infrastructure that plans, creates, and optimizes digital advertising across channels. Its products include Prism (campaign performance optimization and cross-channel analytics), Adroom (generative AI creative production for ad assets), and Visibility (AI-search presence tracking and optimization). Pixis connects directly to marketing and ad platforms such as Google, Meta, and Salesforce to automate media buying, creative generation, and performance optimization from one place. The company is backed by SoftBank Vision Fund, with engineering operations in India. Pixis is an enterprise, demo-led SaaS platform: it publishes end-user product documentation for Prism at prism-docs.pixis.ai but no public developer API, no OpenAPI or other machine-readable API contract, no SDKs, and no pricing. The one machine-readable document it does serve is an OpenID Connect discovery
  document at auth.pixis.ai for application login.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pixis.png
layout: provider
modified: '2026-08-12'
name: Pixis
nav: Providers
network: true
overview: 'Pixis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Advertising, Marketing, and Artificial Intelligence.


  Pixis'' developer surface includes engineering blog, documentation, support, signup flow, authentication, and 15 more developer resources.'
plans:
- name: Pixis Plans Pricing
  plan_count: 0
  slug: pixis-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Pixis Rate Limits
  slug: pixis-rate-limits
scopes:
- name: Pixis Scopes
  scope_count: 14
  slug: pixis-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.67
      facet: regulatory
      mean: 17.9
      score: 29.0
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 21.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pixis/pixis-2026-09-02T151404.png
security:
- kind: authentication
  name: Pixis Authentication
  slug: pixis-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pixis Domain Security
  slug: pixis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pixis Vulnerability Disclosure
  slug: pixis-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Pixis Trust Center
  slug: pixis-trust-center
  summary_line: SOC 2, ISO
slug: pixis
tags:
- Company
- Enterprise
- Advertising
- Marketing
- Artificial Intelligence
- Generative AI
- AdTech
- Marketing Automation
website: https://pixis.ai/
---
