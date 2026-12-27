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
  url: https://proof.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.proof.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proof.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proof.xyz/privacy
- group: agent
  href: https://artifacts.apis.io/proof/llms/proof-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proof-llms.txt
- group: auth
  href: https://artifacts.apis.io/proof/security/proof-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proof-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/proof/terms/proof-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proof-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proof/privacy/proof-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proof-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proof/eligibility/proof-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proof-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/proof/ai-preferences/proof-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/proof-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/proof/data-license/proof-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proof-data-license.yml
created: '2026-07-17'
description: PROOF is a digital art and NFT platform built on the belief that "art is proof of our collective humanity." It is the company behind Moonbirds (its flagship profile-picture collection), the 1,000-member PROOF Collective, and collections including Oddities, Mythics, and the Grails art-collector experience, alongside the Lunar Society community-governance program, a research arm, live events, and a podcast. PROOF is backed by a16z and Kindred Ventures. Its public surface is a consumer/collector documentation site (docs.proof.xyz) and marketing site; PROOF does not currently publish a programmatic developer API, OpenAPI spec, SDKs, or webhooks.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proof.png
layout: provider
modified: '2026-07-20'
name: PROOF
nav: Providers
network: true
overview: 'PROOF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NFT, Digital Art, Web3, and Collectibles.


  PROOF''s developer surface includes documentation and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proof/proof-2026-09-02T152147.png
security:
- kind: domain-security
  name: PROOF Domain Security
  slug: proof-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: proof
tags:
- Company
- NFT
- Digital Art
- Web3
- Collectibles
- Blockchain
- Community
- Ethereum
website: https://proof.xyz/
---
