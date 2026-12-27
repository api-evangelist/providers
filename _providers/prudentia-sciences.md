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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.prudentiasciences.com
- group: company
  title: ''
  type: About
  url: https://www.prudentiasciences.com/about
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.prudentiasciences.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.prudentiasciences.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prudentiasciences.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prudentiasciences.com/legal/terms
- group: auth
  href: https://artifacts.apis.io/prudentia-sciences/security/prudentia-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prudentia-sciences-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prudentia-sciences/terms/prudentia-sciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prudentia-sciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prudentia-sciences/privacy/prudentia-sciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prudentia-sciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prudentia-sciences/compliance/prudentia-sciences-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prudentia-sciences-compliance.yml
- group: other
  href: https://artifacts.apis.io/prudentia-sciences/eligibility/prudentia-sciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prudentia-sciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prudentia-sciences/ai-preferences/prudentia-sciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prudentia-sciences-ai-preferences.yml
created: '2026-07-17'
description: Prudentia Sciences provides a scientific intelligence layer powering life-sciences dealmaking. The platform unifies fragmented pharmaceutical and biotech data sources, applies expert-developed evaluation frameworks, and applies AI trained on drug development so that pharma companies, biotech firms, investors, and deal teams can assess pharmaceutical assets faster and with more confidence during M&A and licensing transactions. Surfaced as a portfolio company of GV (Google Ventures). No public API or developer surface was found during enrichment; the company operates as a single-tenant, SOC 2-aligned SaaS platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prudentia-sciences.png
layout: provider
modified: '2026-07-20'
name: Prudentia Sciences
nav: Providers
network: true
overview: Prudentia Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, Biotechnology, and Mergers and Acquisitions.
random_paper: 22
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prudentia-sciences/prudentia-sciences-2026-09-02T152251.png
security:
- kind: domain-security
  name: Prudentia Sciences Domain Security
  slug: prudentia-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prudentia Sciences Trust Center
  slug: prudentia-sciences-trust-center
  summary_line: SOC 2
slug: prudentia-sciences
tags:
- Company
- Life Sciences
- Pharmaceuticals
- Biotechnology
- Mergers and Acquisitions
- Artificial Intelligence
- Data
- Due Diligence
website: https://www.prudentiasciences.com
---
