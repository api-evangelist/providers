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
- group: other
  href: https://artifacts.apis.io/biocartesian/hosts/biocartesian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biocartesian-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biocartesian.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biocartesian.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/biocartesian/security/biocartesian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biocartesian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biocartesian.com
coverage:
  checked: '2026-12-11'
  detail: The main website is a Framer‑generated JavaScript site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.biocartesian.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Biocartesian provides optical pooled screening technology for functional genomics, enabling researchers to connect pooled genetic perturbations to single‑cell imaging phenotypes using its ARADIA™ platform. The company offers high‑throughput microscopy‑native screens for CRISPR guides, CARs, UTRs, and engineered barcodes, delivering detailed morphological, protein, RNA, spatial, and live‑cell phenotype data.
image: https://framerusercontent.com/images/Wy0ce7bXFwRENSYnHyhw0Th3Q.png
layout: provider
modified: '2026-12-10'
name: Biocartesian
nav: Providers
network: true
overview: Biocartesian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Microscopy, CRISPR, Car, and UTR.
random_paper: 28
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.67
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Biocartesian Domain Security
  slug: biocartesian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biocartesian
tags:
- Microscopy
- CRISPR
- Car
- UTR
website: https://www.biocartesian.com
---
