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
  url: https://assetreality.com/
- group: start
  title: ''
  type: Login
  url: https://custody.assetreality.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.assetreality.com/#get-started
- group: operate
  title: ''
  type: Support
  url: https://www.assetreality.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.assetreality.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assetreality.com/terms/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assetreality.com/policies/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.assetreality.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/asset-reality/security/asset-reality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asset-reality-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/asset-reality/terms/asset-reality-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asset-reality-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asset-reality/privacy/asset-reality-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asset-reality-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asset-reality/eligibility/asset-reality-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asset-reality-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asset-reality/ai-preferences/asset-reality-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asset-reality-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asset-reality/data-license/asset-reality-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asset-reality-data-license.yml
created: '2026-07-17'
description: Asset Reality builds end-to-end software infrastructure for the seizure, management, custody, and disposal of both physical and virtual (crypto) assets, purpose-built for law enforcement, defense, and government agencies. Its platform unifies the asset-recovery lifecycle across four solutions — SEIZE, MANAGE, DEPLOY, and ESCROW — replacing clipboard-and-spreadsheet legacy processes with a single system that preserves asset value through investigation, confiscation, forfeiture, and reallocation to public purposes. The company is FCA-authorized to offer crypto custody in the UK, integrates with providers such as Fireblocks and Taxbit, and runs an Academy offering virtual-asset seizure certifications.
image: https://cdn.prod.website-files.com/67a9d7188d986241c7ba017b/67a9d7188d986241c7ba01ca_webclip_ar.png
layout: provider
modified: '2026-07-18'
name: Asset Reality
nav: Providers
network: true
overview: 'Asset Reality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Asset Recovery, Crypto Custody, Digital Assets, and Law Enforcement.


  Asset Reality''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 14.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asset-reality/asset-reality-2026-07-25T201439.png
security:
- kind: domain-security
  name: Asset Reality Domain Security
  slug: asset-reality-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asset-reality
tags:
- Company
- Asset Recovery
- Crypto Custody
- Digital Assets
- Law Enforcement
- GovTech
- RegTech
- Compliance
- Fraud Prevention
- Blockchain Forensics
website: https://assetreality.com/
---
