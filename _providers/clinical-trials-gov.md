---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ClinicalTrials.gov Agentic Access
  operation_count: 9
  slug: clinical-trials-gov-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: 'RETIRED. The Classic API was withdrawn in June 2024 and its endpoints now return HTTP 404 (probed 2026-09-06: /api/query/full_studies and /api/info/data_vrs both 404). It is retained here only so cons'
  name: ClinicalTrials.gov Classic API
  slug: classic-api
- description: ClinicalTrials.gov provides bulk CSV and JSON downloads of the full study registry through the data-api download endpoints. These artifacts support large-scale analytics, archival, and offline mirrors
  name: ClinicalTrials.gov Bulk Downloads
  slug: bulk-downloads
- description: AACT (Aggregate Analysis of ClinicalTrials.gov) is a publicly available relational database of all ClinicalTrials.gov study content maintained by the Clinical Trials Transformation Initiative (CTTI) a
  name: AACT Database
  slug: aact
- baseURL: https://clinicaltrials.gov/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from ClinicalTrials.gov — 3 operation(s) for stats.
  name: ClinicalTrials.gov Stats API
  slug: clinical-trials-gov-stats-api
- baseURL: https://clinicaltrials.gov/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Studies API from ClinicalTrials.gov — 5 operation(s) for studies.
  name: ClinicalTrials.gov Studies API
  slug: clinical-trials-gov-studies-api
- baseURL: https://clinicaltrials.gov/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Version API from ClinicalTrials.gov — 1 operation(s) for version.
  name: ClinicalTrials.gov Version API
  slug: clinical-trials-gov-version-api
artifact_total: 20
collections:
- collection_type: open
  name: ClinicalTrials.gov Data API v2 Stats API
  slug: open-clinical-trials-gov-stats-api
- collection_type: open
  name: ClinicalTrials.gov Data API v2 Stats Studies API
  slug: open-clinical-trials-gov-studies-api
- collection_type: open
  name: ClinicalTrials.gov Data API v2 Stats Version API
  slug: open-clinical-trials-gov-version-api
- collection_type: open
  name: ClinicalTrials.gov Data API v2
  slug: open-clinical-trials-gov
common:
- group: other
  href: https://artifacts.apis.io/clinical-trials-gov/capabilities/clinical-trials-gov-capability-edges.yml
  title: ClinicalTrials.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/clinical-trials-gov-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://clinicaltrials.gov/about-site/terms-conditions
- group: company
  title: ''
  type: Blog
  url: https://clinicaltrials.gov/blog/
- group: agent
  href: https://artifacts.apis.io/clinical-trials-gov/agentic-access/clinical-trials-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clinical-trials-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clinical-trials-gov/security/clinical-trials-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinical-trials-gov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinicaltrials.gov/
- group: company
  title: ''
  type: About
  url: https://clinicaltrials.gov/about-site
- group: docs
  title: ''
  type: Documentation
  url: https://clinicaltrials.gov/data-api/api
- group: start
  title: ''
  type: Portal
  url: https://clinicaltrials.gov/data-api
- group: other
  title: ''
  type: X-Glossary
  url: https://clinicaltrials.gov/study-basics/glossary
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nlm.nih.gov/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clinicaltrials.gov/about-site/terms-conditions
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/json-ld/clinical-trials-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clinical-trials-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/rules/clinical-trials-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/clinical-trials-gov-rules.yml
- group: docs
  title: ''
  type: APIReference
  url: https://clinicaltrials.gov/data-api/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clinicaltrials.gov/data-api/about-api
- group: operate
  title: ''
  type: Support
  url: https://support.nlm.nih.gov/
- group: operate
  title: ''
  type: FAQ
  url: https://clinicaltrials.gov/policy/faq
- group: company
  title: ''
  type: Newsroom
  url: https://clinicaltrials.gov/about-site/news-and-updates
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://clinicaltrials.gov/about-site/release-notes
- group: operate
  title: ''
  type: ChangeLog
  url: https://clinicaltrials.gov/about-site/release-notes
- group: operate
  href: https://artifacts.apis.io/clinical-trials-gov/changelog/clinical-trials-gov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clinical-trials-gov-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://clinicaltrials.gov/data-api/about-api/api-migration
- group: build
  href: https://artifacts.apis.io/clinical-trials-gov/packages/clinical-trials-gov-packages.yml
  title: ''
  type: Packages
  url: packages/clinical-trials-gov-packages.yml
- group: agent
  href: https://artifacts.apis.io/clinical-trials-gov/mcp/clinical-trials-gov-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clinical-trials-gov-mcp.yml
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/conformance/clinical-trials-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clinical-trials-gov-conformance.yml
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/errors/clinical-trials-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clinical-trials-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/lifecycle/clinical-trials-gov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clinical-trials-gov-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/clinical-trials-gov/authentication/clinical-trials-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clinical-trials-gov-authentication.yml
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/conventions/clinical-trials-gov-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clinical-trials-gov-conventions.yml
- group: design
  href: https://artifacts.apis.io/clinical-trials-gov/data-model/clinical-trials-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clinical-trials-gov-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/clinical-trials-gov/plans/clinical-trials-gov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinical-trials-gov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clinical-trials-gov/rate-limits/clinical-trials-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clinical-trials-gov-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/clinical-trials-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/clinical-trials-gov/terms/clinical-trials-gov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clinical-trials-gov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clinical-trials-gov/eligibility/clinical-trials-gov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clinical-trials-gov-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clinical-trials-gov/data-license/clinical-trials-gov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clinical-trials-gov-data-license.yml
created: '2024-01-01'
description: ClinicalTrials.gov is the U.S. National Institutes of Health (NIH) registry and results database of publicly and privately supported clinical studies of human participants conducted around the world. Operated by the National Library of Medicine (NLM), it provides a modern REST API (data-api v2) that returns study records, study metadata, search areas, and field definitions in JSON. The predecessor classic API remains available for legacy consumers but is being phased out in favor of the v2 API. Data is in the public domain and freely accessible without authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clinical-trials-gov.png
jsonld:
- class_count: 0
  name: Clinical Trials Gov Context
  property_count: 7
  slug: clinical-trials-gov-context
layout: provider
mcp_servers:
- description: A CANDIDATE tool list derived from the ClinicalTrials.gov Data API v2 OpenAPI operations. The National Library of Medicine does not publish an MCP server for ClinicalTrials.gov — no hosted endpoint, n
  name: ClinicalTrials.gov Data API v2 (candidate MCP surface)
  slug: clinicaltrials-gov-data-api-v2-candidate-mcp-surface
modified: '2026-10-06'
name: ClinicalTrials.gov
nav: Providers
network: true
overview: 'ClinicalTrials.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Stats API, Studies API, Version API, and 3 more. Tagged areas include Clinical Trials, Government, Health, NIH, and Open Data.


  The ClinicalTrials.gov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClinicalTrials.gov''s developer surface includes pricing, engineering blog, documentation, developer portal, API reference, getting-started guide, support, and 30 more developer resources.'
plans:
- name: ClinicalTrials.gov Plans Pricing
  plan_count: 1
  slug: clinical-trials-gov-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ClinicalTrials.gov Rate Limits
  slug: clinical-trials-gov-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: ClinicalTrials.gov API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: clinical-trials-gov-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 13.3
      score: 18.3
      weight: 0.15
    base: 35.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.84
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 47.7
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/clinical-trials-gov/clinical-trials-gov-2026-06-20T174525.png
security:
- kind: authentication
  name: ClinicalTrials.gov Authentication
  slug: clinical-trials-gov-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ClinicalTrials.gov Domain Security
  slug: clinical-trials-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: clinical-trials-gov-find-studies
  slug: clinical-trials-gov-find-studies
  url: https://artifacts.apis.io/clinical-trials-gov/skills/clinical-trials-gov-find-studies.md
- name: clinical-trials-gov-get-study-record
  slug: clinical-trials-gov-get-study-record
  url: https://artifacts.apis.io/clinical-trials-gov/skills/clinical-trials-gov-get-study-record.md
slug: clinical-trials-gov
tags:
- Clinical Trials
- Government
- Health
- NIH
- Open Data
- Public Health
- Research
website: https://clinicaltrials.gov/
---
