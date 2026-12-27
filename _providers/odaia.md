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
- group: company
  title: ''
  type: Website
  url: https://www.odaia.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.odaia.ai/blog
- group: company
  title: ''
  type: About
  url: https://www.odaia.ai/about
- group: operate
  title: ''
  type: Support
  url: https://www.odaia.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.odaia.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.odaia.ai/
- group: agent
  href: https://artifacts.apis.io/odaia/llms/odaia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odaia-llms.txt
- group: auth
  href: https://artifacts.apis.io/odaia/security/odaia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odaia-domain-security.yml
- group: other
  href: https://artifacts.apis.io/odaia/privacy/odaia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/odaia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/odaia/compliance/odaia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/odaia-compliance.yml
created: '2026-07-17'
description: ODAIA is a commercial intelligence platform for the pharmaceutical industry, using AI to replace manual analysis and static annual segmentation with real-time, predictive insights. Its products (ODAIA Field, Marketing Intelligence, and Opportunity Analysis) help pharma field reps, brand marketers, and commercial operations teams identify the right healthcare professionals (HCPs), prioritize outreach, and surface untapped prescription opportunities. ODAIA integrates with Veeva CRM to deliver insights directly inside existing rep workflows. It is a Toronto-based, enterprise-focused SaaS vendor backed by Threshold Ventures; the product is sold via sales/discovery calls rather than a self-service public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/odaia.png
layout: provider
modified: '2026-07-20'
name: ODAIA
nav: Providers
network: true
overview: 'ODAIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pharmaceuticals, Life Sciences, and Commercial Intelligence.


  ODAIA''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/odaia/odaia-2026-08-07T185947.png
security:
- kind: domain-security
  name: ODAIA Domain Security
  slug: odaia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: odaia
tags:
- Company
- Artificial Intelligence
- Pharmaceuticals
- Life Sciences
- Commercial Intelligence
- Healthcare
- Analytics
- Software-as-a-Service
- HCP Engagement
website: https://www.odaia.ai/
---
