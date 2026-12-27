---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    openapi_examples: documented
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
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An unauthenticated, read-only JSON endpoint published on Immunefi's own domain that returns the complete catalog of bug bounty programs listed on the platform. Each record carries the project name and
  name: Immunefi Bug Bounty Programs API
  slug: bounties
artifact_total: 8
asyncapis:
- description: ''
  name: Immunefi Webhooks
  slug: immunefi-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/immunefi/rate-limits/immunefi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/immunefi-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://immunefi.com/
- group: company
  title: ''
  type: Blog
  url: https://immunefi.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://immunefi.com/blog/feed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/immunefi-team
- group: operate
  title: ''
  type: Support
  url: https://immunefisupport.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immunefi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immunefi.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://bugs.immunefi.com/
- group: auth
  title: ''
  type: Security
  url: https://immunefi.com/bug-bounty/immunefi/
- group: auth
  href: https://artifacts.apis.io/immunefi/security/immunefi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/immunefi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immunefi/security/immunefi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunefi-domain-security.yml
- group: design
  href: https://artifacts.apis.io/immunefi/asyncapi/immunefi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/immunefi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/immunefi/conformance/immunefi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immunefi-conformance.yml
- group: design
  href: https://artifacts.apis.io/immunefi/conventions/immunefi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/immunefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/immunefi/lifecycle/immunefi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/immunefi-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/immunefi/packages/immunefi-packages.yml
  title: ''
  type: Packages
  url: packages/immunefi-packages.yml
- group: commercial
  href: https://artifacts.apis.io/immunefi/plans/immunefi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/immunefi-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/immunefi/llms/immunefi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immunefi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/immunefi/terms/immunefi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/immunefi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/immunefi/privacy/immunefi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immunefi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/immunefi/eligibility/immunefi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/immunefi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/immunefi/ai-preferences/immunefi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/immunefi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/immunefi/data-license/immunefi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/immunefi-data-license.yml
created: '2026-08-23'
description: Immunefi is a crowdsourced web3 security platform that operates the largest onchain bug bounty ecosystem, connecting security researchers with blockchain protocols and rewarding them for responsibly disclosed vulnerabilities. Alongside bug bounties it runs audit competitions and attackathons, PR reviews, Safe Harbor agreements, onchain monitoring, and Magnus, a unified security command center. Immunefi authors and versions the Immunefi Vulnerability Severity Classification System, the severity taxonomy most web3 bounty programs are written against. Its only public machine-readable surface is an unauthenticated JSON endpoint at immunefi.com/public-api/bounties.json that returns the full catalog of live bug bounty programs, including assets in scope, reward tables by severity, impacts, ecosystems and program metadata.
examples:
- key_count: 59
  name: Immunefi Bounty Program Example
  slug: immunefi-bounty-program-example
image: https://images.ctfassets.net/t3wqy70tc3bv/1XjTFUMSo1pLNrTF0aIH4U/353cf547e2cd9dcfc4e464ce9c328c07/Logo_square.png
layout: provider
modified: '2026-08-23'
name: Immunefi
nav: Providers
network: true
overview: 'Immunefi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Bug Bounty, Vulnerability Disclosure, and Web3.


  The Immunefi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Immunefi''s developer surface includes engineering blog, support, signup flow, and 21 more developer resources.'
plans:
- name: Immunefi Plans Pricing
  plan_count: 0
  slug: immunefi-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Immunefi Rate Limits
  slug: immunefi-rate-limits
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 45.3
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 35.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immunefi/immunefi-2026-09-02T145845.png
security:
- kind: authentication
  name: Immunefi Authentication
  slug: immunefi-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Immunefi Domain Security
  slug: immunefi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Immunefi Vulnerability Disclosure
  slug: immunefi-vulnerability-disclosure
  summary_line: no policy recorded
slug: immunefi
tags:
- Company
- Security
- Bug Bounty
- Vulnerability Disclosure
- Web3
- Blockchain
- Smart Contracts
- Application Security
- Cryptocurrency
- Crowdsourced Security
website: https://immunefi.com/
---
