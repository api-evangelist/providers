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
- group: operate
  href: https://artifacts.apis.io/aimlds-org/changelog/aimlds-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aimlds-org-changelog.yml
- group: agent
  href: https://artifacts.apis.io/aimlds-org/llms/aimlds-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimlds-org-llms.txt
- group: other
  href: https://artifacts.apis.io/aimlds-org/hosts/aimlds-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimlds-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimlds-org/vendors/aimlds-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimlds-org-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://aimlds.org/tag/trust
- group: auth
  title: ''
  type: Security
  url: https://aimlds.org/tag/security
- group: operate
  title: ''
  type: Roadmap
  url: https://aimlds.org/tag/roadmap
- group: docs
  title: ''
  type: Documentation
  url: https://aimlds.org/tag/documentation
- group: auth
  href: https://artifacts.apis.io/aimlds-org/security/aimlds-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimlds-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimlds.org/
- group: docs
  title: ''
  type: APIReference
  url: https://aimlds.org/registry
- group: operate
  title: ''
  type: Changelog
  url: https://aimlds.org/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimlds.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimlds.org/privacy
- group: commercial
  href: https://artifacts.apis.io/aimlds-org/terms/aimlds-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimlds-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimlds-org/privacy/aimlds-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimlds-org-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aimlds-org/ai-preferences/aimlds-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aimlds-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aimlds-org/data-license/aimlds-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aimlds-org-data-license.yml
created: '2026-11-01'
description: aimlds.org is a curated space for developer knowledge, offering ideas, notes, long reads, and tools. It provides clean, concise, and clear content across papers, books, and various AI‑related utilities such as Sanity Check, CodeTopo, AECP, Research Analyst reports, TransformationSpine, Budget & Economy Engine, CipherNotes, PDF Extractor, and AppDocStudio. The platform emphasizes minimal filler, focusing on high‑quality, actionable information for software engineers and researchers.
image: https://aimlds.org/og.png
layout: provider
modified: '2026-11-01'
name: aimlds
nav: Providers
network: true
overview: 'aimlds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge, Tools, Documentation, and Community.


  aimlds'' developer surface includes changelog, documentation, API reference, and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aimlds-org/aimlds-org-2026-12-08T092208.png
security:
- kind: domain-security
  name: aimlds Domain Security
  slug: aimlds-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimlds-org
tags:
- Artificial Intelligence
- Knowledge
- Tools
- Documentation
- Community
website: https://aimlds.org/
---
