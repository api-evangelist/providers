---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST-first JSON API to Contently's vetted creative network and project workflow. Search creators, open NDA-scoped projects, brief and message contributors, submit draft reviews, approve and pay out wo
  name: Contently Talent API
  slug: contently-talent-api
artifact_total: 9
asyncapis:
- description: ''
  name: Contently Webhooks
  slug: contently-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://contently.com
- group: docs
  title: ''
  type: Documentation
  url: https://contently.com/platform/talent-api/
- group: docs
  title: ''
  type: APIReference
  url: https://contently.com/platform/talent-api/
- group: company
  title: ''
  type: Blog
  url: https://contently.com/strategist/
- group: operate
  title: ''
  type: Support
  url: https://support.contently.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contently
- group: start
  title: ''
  type: Login
  url: https://contently.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contently.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contently.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://contently.com/trust/security/
- group: auth
  title: ''
  type: Security
  url: https://contently.com/trust/security/
- group: auth
  href: https://artifacts.apis.io/contently/security/contently-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contently-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contently/security/contently-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contently-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contently/security/contently-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contently-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/contently/lifecycle/contently-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contently-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/contently/authentication/contently-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contently-authentication.yml
- group: design
  href: https://artifacts.apis.io/contently/asyncapi/contently-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contently-webhooks.yml
- group: design
  href: https://artifacts.apis.io/contently/conventions/contently-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contently-conventions.yml
- group: design
  href: https://artifacts.apis.io/contently/conformance/contently-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contently-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/contently/plans/contently-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contently-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/contently/rate-limits/contently-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contently-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/contently/packages/contently-packages.yml
  title: ''
  type: Packages
  url: packages/contently-packages.yml
- group: agent
  href: https://artifacts.apis.io/contently/llms/contently-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contently-llms.txt
- group: commercial
  href: https://artifacts.apis.io/contently/terms/contently-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contently-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contently/privacy/contently-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contently-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contently/compliance/contently-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contently-compliance.yml
- group: other
  href: https://artifacts.apis.io/contently/eligibility/contently-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contently-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/contently/data-license/contently-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contently-data-license.yml
created: '2026-07-17'
description: Contently is an end-to-end content marketing platform pairing enterprise content operations software with a vetted global network of 10,000+ freelance writers, editors, designers, and strategists, positioned for regulated industries such as financial services, healthcare, and insurance. Brands use Contently to plan editorial calendars, source and manage creative talent, run review-and-approval workflows with credentialed reviewers, publish across channels, and measure content performance. For developers Contently documents the Talent API, a REST-first JSON API secured with scoped OAuth2 that lets teams search vetted creators, open NDA-scoped projects, brief and message contributors, submit draft reviews, approve and pay out work, and check funded balances, with state-change webhooks over Slack, Teams, or raw HTTP. Contently also advertises an MCP server registering six tools, though no endpoint is published. No OpenAPI specification, reference documentation, or developer portal
  is published; API access is obtained through a sales conversation. Contently maintains SOC 2 Type II, GDPR, CCPA, HIPAA (BAA), and FINRA reviewer-pool posture with a published controls matrix.
finops:
- has_sources: true
  method: derived
  name: Contently Finops
  primary_unit: ''
  service_category: ''
  slug: contently-finops
  template: true
image: https://contently.com/wp-content/themes/contently-redesign-theme/assets/images/brand/og-default-1200x630.png
layout: provider
modified: '2026-08-13'
name: Contently
nav: Providers
network: true
overview: 'Contently is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Marketing, Talent Marketplace, Freelance, and Content Creation.


  The Contently catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Contently''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 23 more developer resources.'
plans:
- name: Contently Plans Pricing
  plan_count: 0
  slug: contently-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Contently Rate Limits
  slug: contently-rate-limits
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 40.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 43.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/contently/contently-2026-07-25T210335.png
security:
- kind: authentication
  name: Contently Authentication
  slug: contently-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Contently Domain Security
  slug: contently-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Contently Vulnerability Disclosure
  slug: contently-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Contently Trust Center
  slug: contently-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA, HIPAA, FINRA
slug: contently
tags:
- Company
- Content Marketing
- Talent Marketplace
- Freelance
- Content Creation
- Publishing
- Editorial Workflow
- Regulated Content
- Compliance
website: https://contently.com
---
