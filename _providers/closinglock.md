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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.closinglock.com/
- group: company
  title: ''
  type: Blog
  url: https://www.closinglock.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.closinglock.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.closinglock.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://closinglock.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.closinglock.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.closinglock.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/closinglock/security/closinglock-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/closinglock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/closinglock/well-known/closinglock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/closinglock-security.txt
- group: agent
  href: https://artifacts.apis.io/closinglock/well-known/closinglock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/closinglock-well-known.yml
- group: auth
  href: https://artifacts.apis.io/closinglock/security/closinglock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/closinglock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/closinglock/conformance/closinglock-conformance.yml
  title: ''
  type: Compliance
  url: conformance/closinglock-conformance.yml
- group: design
  href: https://artifacts.apis.io/closinglock/conformance/closinglock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/closinglock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/closinglock/llms/closinglock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/closinglock-llms.txt
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/closinglock_stock/
- group: other
  href: https://artifacts.apis.io/closinglock/privacy/closinglock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/closinglock-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Closinglock ships an end-user closing platform only — its 55-page sitemap contains no developer, API, or integration page, api./docs./developer.closinglock.com do not resolve at all, and its SoftPro, RamQuest, ResWare and DocuSign integrations are built bilaterally by those vendors rather than through any published API program.
  evidence:
  - status: 0
    url: https://api.closinglock.com/
  - status: 0
    url: https://docs.closinglock.com/
  - status: 404
    url: https://closinglock.com/openapi.json
  - status: 404
    url: https://closinglock.com/graphql
  - status: 200
    url: https://www.closinglock.com/page-sitemap.xml
  - status: 404
    url: https://www.closinglock.com/llms.txt
  - status: 200
    url: https://www.closinglock.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Closinglock is an Austin, Texas fintech and fraud-prevention company whose platform secures the money movement and identity checks inside a residential real estate closing. Title companies, real estate attorneys, agents, underwriters and their buyers and sellers use it to share wire instructions over an authenticated channel instead of email, verify identity and bank-account ownership before funds move, collect and disburse funds through SecurePay digital payments, retrieve and verify mortgage payoff statements, manage and e-sign closing documents, run two-way text messaging with the parties to a file, and evidence FinCEN and ALTA Best Practices obligations. The company announced SOC 2 Type II certification in August 2023 and raised a $34M Series B led by Sageview Capital in January 2025. Closinglock ships integrations into the major title production systems — SoftPro, RamQuest and ResWare — plus a DocuSign e-signature partnership, but those integrations are built bilaterally
  with each vendor: as of this profile Closinglock publishes no public developer portal, API reference, or machine-readable contract.'
image: https://www.closinglock.com/wp-content/uploads/2025/12/closing_lock_thumb.png
layout: provider
modified: '2026-08-09'
name: Closinglock
nav: Providers
network: true
overview: 'Closinglock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Title Insurance, Fraud Prevention, Payments, and Identity Verification.


  Closinglock''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 19.5
      score: 17.6
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 12.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/closinglock/closinglock-2026-09-02T145109.png
security:
- kind: domain-security
  name: Closinglock Domain Security
  slug: closinglock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Closinglock Vulnerability Disclosure
  slug: closinglock-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: closinglock
tags:
- Real Estate
- Title Insurance
- Fraud Prevention
- Payments
- Identity Verification
- Document Management
- Fintech
- Compliance
- Security
- Company
website: https://www.closinglock.com/
---
