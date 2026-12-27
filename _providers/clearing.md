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
  url: https://www.clearing.com
- group: start
  title: ''
  type: SignUp
  url: https://clearing.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://clearing.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://clearing.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearing.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearing.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/clearing/security/clearing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearing-domain-security.yml
- group: other
  href: https://artifacts.apis.io/clearing/privacy/clearing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearing/eligibility/clearing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearing-eligibility.yml
created: '2026-07-17'
description: 'Clearing (WTUK Limited trading as Clearing) is a cross-border financial infrastructure provider offering multi-currency accounts, global payments, cross-currency liquidity, and digital-asset settlement to businesses operating internationally. It is a regulated electronic money institution: authorised by the UK FCA under the Electronic Money Regulations (ref 900536), licensed by the Monetary Authority of Singapore as a Major Payments Institution (PS20200445), and registered with FINTRAC in Canada. This record was surfaced as a stub via VC-portfolio tagging (sector originally recorded as healthcare); on enrichment the clearing.com domain resolves to this fintech/payments company, and no public developer API surface was found.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearing.png
layout: provider
modified: '2026-07-18'
name: Clearing
nav: Providers
network: true
overview: 'Clearing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Multi-Currency.


  Clearing''s developer surface includes signup flow, engineering blog, support, and 6 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearing/clearing-2026-07-25T205542.png
security:
- kind: domain-security
  name: Clearing Domain Security
  slug: clearing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clearing
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Multi-Currency
- Electronic Money
- Financial Infrastructure
- Digital Assets
website: https://www.clearing.com
---
