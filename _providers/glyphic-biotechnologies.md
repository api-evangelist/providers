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
- group: auth
  href: https://artifacts.apis.io/glyphic-biotechnologies/security/glyphic-biotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glyphic-biotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glyphic.bio/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glyphic.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glyphic.bio/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://glyphic.bio/#contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://glyphic.bio/faqs
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/glyphicbiotechnologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glyphicbio/
- group: other
  title: ''
  type: X
  url: https://x.com/GlyphicBio
- group: commercial
  href: https://artifacts.apis.io/glyphic-biotechnologies/terms/glyphic-biotechnologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glyphic-biotechnologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glyphic-biotechnologies/privacy/glyphic-biotechnologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glyphic-biotechnologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glyphic-biotechnologies/eligibility/glyphic-biotechnologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glyphic-biotechnologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/glyphic-biotechnologies/data-license/glyphic-biotechnologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glyphic-biotechnologies-data-license.yml
created: '2026-07-17'
description: Glyphic Biotechnologies is a Berkeley, California proteomics company founded in 2021 that is developing ProSE (Protein Sequencing by Expansion) — a de novo, high-throughput, single-molecule protein sequencing technology designed to discriminate all 20 amino acids and their post-translational modifications. The company aims to make massively parallel proteome sequencing broadly accessible for drug discovery and biological research, and is backed by Wing Venture Capital. Glyphic currently publishes no public developer API, SDKs, or documentation surface; this profile captures its identity and domain-security posture in the API Evangelist network.
image: https://public-website-tfib.onrender.com/uploads/social_a5c45b485d.jpg
layout: provider
modified: '2026-07-19'
name: Glyphic Biotechnologies
nav: Providers
network: true
overview: 'Glyphic Biotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proteomics, Protein Sequencing, Biotechnology, and Life Sciences.


  Glyphic Biotechnologies'' developer surface includes support and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glyphic-biotechnologies/glyphic-biotechnologies-2026-07-25T215952.png
security:
- kind: domain-security
  name: Glyphic Biotechnologies Domain Security
  slug: glyphic-biotechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: glyphic-biotechnologies
tags:
- Company
- Proteomics
- Protein Sequencing
- Biotechnology
- Life Sciences
- Single-Molecule Sequencing
- Drug Discovery
website: https://glyphic.bio/
---
