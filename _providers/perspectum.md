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
  href: https://artifacts.apis.io/perspectum/hosts/perspectum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perspectum-hosts.yml
- group: other
  href: https://artifacts.apis.io/perspectum/vendors/perspectum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perspectum-vendors.yml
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
  href: https://artifacts.apis.io/perspectum/security/perspectum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perspectum-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/perspectum/security/perspectum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perspectum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perspectum.com
coverage:
  checked: '2026-12-17'
  detail: Portal requires authorized user login, blocking access to any API documentation.
  evidence:
  - status: 200
    url: https://portal.perspectum.com/
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Perspectum is a precision health company delivering non‑invasive imaging solutions that extract quantitative biomarkers from MRI and other scans. Their technology enables doctors to make faster, more accurate diagnoses across liver, cardiovascular, autoimmune, metabolic and oncology diseases, supporting drug development and personalized patient care. The company provides products such as LiverMultiScan, CoverScan, MRCP+, and Body Composition, and operates a portal for clinicians and researchers.
layout: provider
modified: '2026-12-17'
name: Perspectum
nav: Providers
network: true
overview: 'Perspectum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Imaging, Precision Medicine, Diagnostics, and Artificial Intelligence.


  Perspectum''s developer surface includes pricing and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perspectum Domain Security
  slug: perspectum-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Perspectum Trust Center
  slug: perspectum-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: perspectum
tags:
- Healthcare
- Imaging
- Precision Medicine
- Diagnostics
- Artificial Intelligence
website: https://perspectum.com
---
