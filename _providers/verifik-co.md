---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Verifik AI proxy API providing KYC, KYB, and public-record services via x402 payment model.
  name: Verifik AI
  slug: verifik-ai
- baseURL: https://ai.verifik.co
  baseurl_source: declared
  description: x402-native KYC, KYB, and public-record APIs with strong Latin American coverage. Paid proxy to Verifik; pricing matches tools-manifest.json and runtime x402 middleware.
  name: Verifik AI — x402 KYC & Verifik proxy Api API
  slug: verifik-ai-x402-kyc-verifik-proxy-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/verifik-co/rules/verifik-co-rules.yml
  title: ''
  type: Spectral
  url: rules/verifik-co-rules.yml
- group: design
  href: https://artifacts.apis.io/verifik-co/vocabulary/verifik-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifik-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verifik-co/conformance/verifik-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifik-co-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.verifik.co/
- group: auth
  href: https://artifacts.apis.io/verifik-co/authentication/verifik-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifik-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/verifik-co/errors/verifik-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifik-co-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/verifik-co/llms/verifik-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifik-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifik-co/well-known/verifik-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifik-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifik-co/hosts/verifik-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifik-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifik-co/vendors/verifik-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifik-co-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.verifik.co/smartenroll/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verifik.co/
- group: auth
  href: https://artifacts.apis.io/verifik-co/security/verifik-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/verifik-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/verifik-co/security/verifik-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifik-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifik.co/
created: '2026-11-09'
description: Verifik provides a suite of identity verification APIs for Latin America, offering services such as database screening, password‑less access, facial recognition with liveness detection, document scanning, and the HumanAuthn API for cryptographic authentication. Their platform supports KYC/AML flows, smart access, and smart reporting, targeting fintech, logistics, crypto, hospitality, and other industries across the region.
image: https://verifik.co/wp-content/uploads/2026/01/Verifik-la-mejor-plataforma-de-verificacion-de-identidad-10.webp
layout: provider
modified: '2026-11-09'
name: Verifik
nav: Providers
network: true
overview: 'Verifik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AI — x402 KYC & Verifik proxy Api API, and 1 more. Tagged areas include KYC, AML, and Facial Recognition.


  The Verifik catalog on APIs.io includes 1 Spectral governance ruleset.


  Verifik''s developer surface includes authentication, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Verifik API Rules
  rule_count: 43
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 7
  slug: verifik-co-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 17.9
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verifik Authentication
  slug: verifik-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Verifik Domain Security
  slug: verifik-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Verifik Trust Center
  slug: verifik-co-trust-center
  summary_line: trust center published
slug: verifik-co
tags:
- KYC
- AML
- Facial Recognition
website: https://verifik.co/
---
