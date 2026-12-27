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
- group: other
  href: https://artifacts.apis.io/fides/hosts/fides-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fides-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fides.technology/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fides.technology/en/legal-notice
- group: auth
  title: ''
  type: Security
  url: https://www.fides.technology/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fides.technology/privacypolicy
- group: auth
  href: https://artifacts.apis.io/fides/security/fides-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fides-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fides.technology
- group: commercial
  href: https://artifacts.apis.io/fides/terms/fides-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fides-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fides/privacy/fides-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fides-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fides/compliance/fides-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fides-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/fides/data-license/fides-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fides-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.fides.technology
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Fides Technology provides AI-driven solutions for entity management and corporate governance. Leveraging advanced artificial intelligence, the platform helps companies automate compliance, streamline governance processes, and ensure secure, transparent management of corporate entities. Backed by Sequoia Capital, Fides aims to modernize corporate law through innovative technology, offering tools for secure data handling, regulatory reporting, and governance automation.
layout: provider
modified: '2026-10-23'
name: Fides
nav: Providers
network: true
overview: Fides is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Governance, Compliance, and Entity Management.
random_paper: 3
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fides/fides-2026-11-03T131956.png
security:
- kind: domain-security
  name: Fides Domain Security
  slug: fides-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fides
tags:
- Company
- Artificial Intelligence
- Governance
- Compliance
- Entity Management
website: https://www.fides.technology
---
