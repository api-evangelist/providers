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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.authorea.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/authorea
- group: agent
  href: https://artifacts.apis.io/authorea/well-known/authorea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authorea-well-known.yml
- group: auth
  href: https://artifacts.apis.io/authorea/well-known/authorea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/authorea-security.txt
- group: auth
  href: https://artifacts.apis.io/authorea/security/authorea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/authorea-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.authorea.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/authorea/security/authorea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authorea-domain-security.yml
created: '2026-07-17'
description: Authorea is a collaborative online platform for writing, editing, reviewing, and publishing scholarly and scientific documents. Founded in 2012 by Alberto Pepe and Nathan Jenkins, it lets researchers co-author articles in rich text or LaTeX, manage citations and references, embed data, figures, and code, run version-controlled review, and export to journal-specific styles. Authorea was acquired by Atypon in 2018 and is now operated as part of John Wiley & Sons, hosted on Atypon's Literatum publishing platform, where it supports preprints, journal submission, and open collaboration for the research community. It has no public developer API today; its earlier REST API was retired after the Wiley/Atypon acquisition, and the GitHub organization now publishes only document-processing tooling (LaTeXML, Pandoc, TeX styling) rather than API client SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/authorea.png
layout: provider
modified: '2026-07-18'
name: Authorea
nav: Providers
network: true
overview: Authorea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scholarly Publishing, Academic Writing, Collaboration, and Research.
random_paper: 17
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Authorea Domain Security
  slug: authorea-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Authorea Vulnerability Disclosure
  slug: authorea-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: authorea
tags:
- Company
- Scholarly Publishing
- Academic Writing
- Collaboration
- Research
- Preprints
- LaTeX
- Wiley
website: https://www.authorea.com
---
