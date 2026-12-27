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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://duna.com
- group: auth
  href: https://artifacts.apis.io/duna/security/duna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/duna-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://duna.com/resources/trust
- group: auth
  title: ''
  type: Security
  url: https://duna.com/resources/trust
- group: auth
  href: https://artifacts.apis.io/duna/security/duna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duna/well-known/duna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duna-security.txt
- group: agent
  href: https://artifacts.apis.io/duna/well-known/duna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/duna/security/duna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duna-domain-security.yml
- group: design
  href: https://artifacts.apis.io/duna/lifecycle/duna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duna-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.duna.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duna.com/resources/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://duna.com/news
- group: other
  href: https://artifacts.apis.io/duna/privacy/duna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/duna/compliance/duna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/duna-compliance.yml
created: '2026-07-17'
description: 'Duna is an AI-native business identity platform for KYB (Know Your Business), KYC (Know Your Customer), AML (Anti-Money Laundering), and lifecycle compliance. It accelerates enterprise business onboarding by turning compliance policy into auditable code via a policy engine, using AI agents for document verification and periodic reviews, with deep localization across 210+ business registries and 7+ languages. Duna serves fintechs, banks, and platforms including Plaid, Moss, and Bol, and is backed by Index Ventures. Note: docs.duna.com is password-protected, so no public API reference, OpenAPI, or developer portal was available at enrichment time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duna.png
layout: provider
modified: '2026-07-18'
name: Duna
nav: Providers
network: true
overview: 'Duna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, KYB, and KYC.


  Duna''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 14.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duna/duna-2026-07-25T212503.png
security:
- kind: domain-security
  name: Duna Domain Security
  slug: duna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Duna Vulnerability Disclosure
  slug: duna-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Duna Trust Center
  slug: duna-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: duna
tags:
- Company
- Fintech
- Compliance
- KYB
- KYC
- AML
- Identity Verification
- Onboarding
- RegTech
website: https://duna.com
---
