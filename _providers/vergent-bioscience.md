---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, anonymous Model Context Protocol endpoint served on the company's own host and advertised from its own llms.txt. Provided by the Wix Site MCP platform rather than authored by Vergent, it expos
  name: Vergent Bioscience Site MCP
  slug: vergent-bioscience-site-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/vergent-bioscience/rate-limits/vergent-bioscience-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vergent-bioscience-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/vergent-bioscience/security/vergent-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vergent-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vergentbio.com/
- group: agent
  href: https://artifacts.apis.io/vergent-bioscience/llms/vergent-bioscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vergent-bioscience-llms.txt
- group: design
  href: https://artifacts.apis.io/vergent-bioscience/conformance/vergent-bioscience-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vergent-bioscience-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/vergent-bioscience/plans/vergent-bioscience-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vergent-bioscience-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: https://www.vergentbio.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vergentbio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vergentbio.com/privacy
- group: commercial
  href: https://artifacts.apis.io/vergent-bioscience/terms/vergent-bioscience-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vergent-bioscience-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vergent-bioscience/privacy/vergent-bioscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vergent-bioscience-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vergent-bioscience/eligibility/vergent-bioscience-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vergent-bioscience-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vergent-bioscience/data-license/vergent-bioscience-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vergent-bioscience-data-license.yml
created: '2026-09-02'
description: Vergent Bioscience is a clinical-stage biotechnology company headquartered in Minneapolis, Minnesota, developing tumor-targeted fluorescent imaging agents for real-time intraoperative tumor visualization. Its lead compound, abenacianine for injection (VGT-309), is designed to let surgeons see previously undetected or difficult-to-find tumors during minimally invasive and robotic-assisted cancer surgery so that all tumor tissue can be removed in a single procedure. The company is first evaluating VGT-309 in lung cancer with the stated intent to expand into a wide range of solid tumors. Vergent publishes no developer program, no REST or GraphQL API, and no SDKs — it is a therapeutics and imaging-agent developer, not a software vendor. The only machine-readable surfaces on its own domain are a Wix-platform-generated llms.txt and a live, anonymous Model Context Protocol endpoint at /_api/mcp that exposes nine site-content and Wix-platform tools.
image: https://static.wixstatic.com/media/608efe_20a2e114600643b69837255747a0ffe5~mv2.jpg
layout: provider
mcp_servers:
- description: Vergent Bioscience serves a live, anonymous Model Context Protocol endpoint from its own domain at https://www.vergentbio.com/_api/mcp. The server is provided by the Wix Site MCP platform (the company
  name: Vergent Bioscience Site MCP
  slug: vergent-bioscience-site-mcp
modified: '2026-09-02'
name: Vergent Bioscience
nav: Providers
network: true
overview: 'Vergent Bioscience is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Healthcare, and Medical Imaging.


  Vergent Bioscience''s developer surface includes support and 12 more developer resources.'
plans:
- name: Vergent Bioscience Plans Pricing
  plan_count: 0
  slug: vergent-bioscience-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Vergent Bioscience Rate Limits
  slug: vergent-bioscience-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vergent-bioscience/vergent-bioscience-2026-10-11T132847.png
security:
- kind: authentication
  name: Vergent Bioscience Authentication
  slug: vergent-bioscience-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Vergent Bioscience Domain Security
  slug: vergent-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vergent-bioscience
tags:
- Company
- Biotechnology
- Life Sciences
- Healthcare
- Medical Imaging
- Oncology
- Surgery
- Clinical Trials
- MCP
website: https://www.vergentbio.com/
---
