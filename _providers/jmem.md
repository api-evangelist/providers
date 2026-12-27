---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://jmemtek.com
- group: company
  title: ''
  type: Blog
  url: https://www.jmemtek.com/news/
- group: other
  title: ''
  type: Whitepapers
  url: https://www.jmemtek.com/whitepaper/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jmemtek.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jmemtek.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jmemtek
- group: auth
  href: https://artifacts.apis.io/jmem/security/jmem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jmem-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jmem/llms/jmem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jmem-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jmem/terms/jmem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jmem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jmem/privacy/jmem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jmem-privacy-policy.yml
created: '2026-07-17'
description: JMEM (Jmem Tek) is an upstream semiconductor company specializing in Application-Specific Integrated Circuit (ASIC) solutions for quantum-resilient cybersecurity. The company designs hardware security intellectual property and provides IC design services, offering products such as JRoot, JPUF, JCrypt, and JShield, along with Zanker, described as the world's first PUF-based post-quantum cryptography (PQC) chip. Its NIST-aligned, quantum-safe encryption and hardware-anchored identity authentication protect chips against counterfeiting and unauthorized modification across UAV, automotive, surveillance, and fintech applications. JMEM is a portfolio company of 500 Global, added to the API Evangelist network and enriched from its public web presence; it publishes no public API or developer surface at this time.
image: https://www.jmemtek.com/wp-content/uploads/2025/08/JMEM_Logo_Logotype-01_0-1-e1752571035520.png
layout: provider
modified: '2026-07-19'
name: JMEM
nav: Providers
network: true
overview: 'JMEM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Cybersecurity, Post-Quantum Cryptography, and Hardware Security.


  JMEM''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jmem/jmem-2026-07-25T223214.png
security:
- kind: domain-security
  name: JMEM Domain Security
  slug: jmem-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jmem
tags:
- Company
- Semiconductors
- Cybersecurity
- Post-Quantum Cryptography
- Hardware Security
- ASIC
- PUF
- Encryption
website: https://jmemtek.com
---
