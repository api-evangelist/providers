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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/aminochain/security/aminochain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aminochain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aminochain.io
- group: company
  title: ''
  type: Blog
  url: https://aminochain.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aminochain.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aminochain.io/terms
- group: other
  title: ''
  type: X
  url: https://x.com/Amino_Chain
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aminochain
- group: commercial
  href: https://artifacts.apis.io/aminochain/terms/aminochain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aminochain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aminochain/privacy/aminochain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aminochain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aminochain/eligibility/aminochain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aminochain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aminochain/ai-preferences/aminochain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aminochain-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aminochain/data-license/aminochain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aminochain-data-license.yml
created: '2026-07-17'
description: AminoChain operates a transparent, decentralized research ecosystem for patient-centric biomedical research. Its Specimen Center helps researchers discover and access legacy biospecimens through decentralized specimen discovery and collaboration, while its Donor Platform enables prospective participant registries and manages participant involvement in studies. The platform emphasizes privacy-preserving re-engagement, cryptographic tracking of biospecimens, auditable consent, and benefit-sharing models that return value to patients and donors. Backed by a16z. AminoChain currently exposes no public developer API, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aminochain.png
layout: provider
modified: '2026-07-17'
name: AminoChain
nav: Providers
network: true
overview: 'AminoChain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biomedical Research, Biobanking, and Specimen Discovery.


  AminoChain''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aminochain/aminochain-2026-07-25T200106.png
security:
- kind: domain-security
  name: AminoChain Domain Security
  slug: aminochain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aminochain
tags:
- Company
- Biotechnology
- Biomedical Research
- Biobanking
- Specimen Discovery
- Decentralized
- Healthcare
- Consent Management
website: https://aminochain.io
---
