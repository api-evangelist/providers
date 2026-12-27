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
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orbifold.ai/
- group: other
  href: https://artifacts.apis.io/orbifold/hosts/orbifold-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbifold-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbifold/vendors/orbifold-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbifold-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbifold/security/orbifold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbifold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbifold.ai
- group: company
  title: ''
  type: Blog
  url: https://www.orbifold.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbifold.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbifold.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/orbifold/terms/orbifold-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orbifold-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orbifold/privacy/orbifold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orbifold-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orbifold/eligibility/orbifold-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orbifold-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orbifold/ai-preferences/orbifold-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orbifold-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/orbifold/data-license/orbifold-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orbifold-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Documentation pages return 404 HTML shells without machine-readable specs.
  evidence:
  - status: 404
    url: https://www.orbifold.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Orbifold AI provides a distributed infrastructure for physical AI, offering a unified multimodal data API that ingests, aligns, and manages real‑world data such as text, images, video, and audio. Their platform enables engineers, data scientists, and product designers to build AI‑driven applications faster, with built‑in compliance, observability, and zero data retention. Backed by Bonfire Ventures, Orbifold aims to replace fragmented pipelines and manual labeling, delivering scalable, cost‑effective AI solutions for enterprises.
layout: provider
modified: '2026-10-21'
name: Orbifold
nav: Providers
network: true
overview: 'Orbifold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data, Infrastructure, and Multi-Modal.


  Orbifold''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbifold/orbifold-2026-11-03T140718.png
security:
- kind: domain-security
  name: Orbifold Domain Security
  slug: orbifold-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orbifold
tags:
- Company
- Artificial Intelligence
- Data
- Infrastructure
- Multi-Modal
website: https://orbifold.ai
---
