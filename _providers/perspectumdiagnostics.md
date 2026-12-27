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
- group: auth
  title: ''
  type: Compliance
  url: https://perspectum.com/compliance-and-trust/
- group: other
  href: https://artifacts.apis.io/perspectumdiagnostics/hosts/perspectumdiagnostics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perspectumdiagnostics-hosts.yml
- group: other
  href: https://artifacts.apis.io/perspectumdiagnostics/vendors/perspectumdiagnostics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perspectumdiagnostics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perspectum.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portal.perspectum.com/static/pdf/Privacy_Policy_v2.0.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://perspectum.com/pricing-builder/
- group: company
  title: ''
  type: Newsroom
  url: https://perspectum.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.perspectum.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Perspectum
- group: auth
  href: https://artifacts.apis.io/perspectumdiagnostics/security/perspectumdiagnostics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perspectumdiagnostics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/perspectumdiagnostics/security/perspectumdiagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perspectumdiagnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perspectum.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://perspectum.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Perspectum is an innovative precision health company delivering advanced, non‑invasive imaging solutions that support clinical decision‑making and patient engagement. It provides technologies such as LiverMultiScan, CoverScan, MRCP+ and Hepatica to help doctors personalize care, improve outcomes and advance research across liver, gastrointestinal, autoimmune, cardiometabolic and oncology fields.
layout: provider
modified: '2026-12-18'
name: Perspectum
nav: Providers
network: true
overview: 'Perspectum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Imaging, Precision Medicine, and Diagnostics.


  Perspectum''s developer surface includes pricing and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.9
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perspectum Domain Security
  slug: perspectumdiagnostics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Perspectum Trust Center
  slug: perspectumdiagnostics-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: perspectumdiagnostics
tags:
- Company
- Health Tech
- Imaging
- Precision Medicine
- Diagnostics
website: https://perspectum.com
---
