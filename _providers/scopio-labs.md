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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/scopio-labs/llms/scopio-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scopio-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/scopio-labs/hosts/scopio-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scopio-labs-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scopiolabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://scopiolabs.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scopiolabs
- group: auth
  href: https://artifacts.apis.io/scopio-labs/security/scopio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scopio-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scopiolabs.com/
coverage:
  checked: '2026-12-21'
  detail: Scopio Labs website provides no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://scopiolabs.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Scopio Labs provides a digital imaging platform that captures full‑field 100× scans of peripheral blood smears and bone‑marrow aspirates and applies AI‑driven cell morphology analysis. The system is sold to clinical hematology and pathology laboratories to replace traditional light microscopy, enable remote slide review, and increase diagnostic efficiency and standardization.
image: https://scopiolabs.com/wp-content/uploads/2024/02/Scopio-Web_share-image-1200x628-R2.jpg
layout: provider
modified: '2026-12-21'
name: Scopio Labs
nav: Providers
network: true
overview: Scopio Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hematology, Digital Pathology, Imaging, and Remote Diagnostics.
random_paper: 36
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scopio Labs Domain Security
  slug: scopio-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scopio-labs
tags:
- Hematology
- Digital Pathology
- Imaging
- Remote Diagnostics
website: https://scopiolabs.com/
---
